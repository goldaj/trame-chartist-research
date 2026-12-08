"""D1-625: fit a causal auxiliary continuation filter."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="ab1d0add4f946a7735ba9b83d7febf164d7c696e"
def arrays(x):
    j=np.arange(13)[:,None]+np.arange(3)[None,:]
    return np.swapaxes(x[:,:,j],1,2).transpose(0,1,3,2),x[:,0,3:]
def learn(a,b,train):
    x=a[train,:9].reshape(-1,a.shape[-2]*a.shape[-1]);y=b[train,:9].ravel()
    return np.linalg.solve(x.T@x/len(x)+.1*np.eye(x.shape[1]),x.T@y/len(x))
def predict(a,b,train):
    c=learn(a,b,train);u=a[:,-4:]
    return dict(cross=u.reshape(len(a),4,6)@c,
        rotated=np.roll(u,1,axis=2).reshape(len(a),4,6)@c,
        body=u[...,0]@learn(a[..., :1],b,train))
def check():
    z=np.ones((3,2,16),dtype=float);z[:,1]=0
    z[0,0]=np.arange(16)%3
    a,b=arrays(z);np.testing.assert_equal(a[0,0,:,0],[0,1,2])
    np.testing.assert_equal(a[0,9,:,0],z[0,0,9:12])
    assert b[0,9]==z[0,0,12]
    train=np.array([True,True,False]);c=learn(a,b,train)
    d=z.copy();d[2]*=-1;d[:2,:,12:]*=-1
    aa,bb=arrays(d);np.testing.assert_equal(learn(aa,bb,train),c)
    assert np.mean(predict(a,b,train)["cross"][1])>.9
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(arrays(word(f)),arrays(word(g)))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);i,ok=source(ht,hx,t-tr.DAY-2*tr.H1);x=word(i);b,z=x.transpose(1,0,2)
    m=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            z.mean(1),abs(z).mean(1),z[:,-4:].mean(1),abs(z[:,-4:]).mean(1)]
    a,b=arrays(x.astype(float));yaux=b[:,-4:]
    keys=("cross","rotated","body","margins")
    acc={k:[0.,0,0] for k in keys if k!="margins"}
    pred={k:q.copy() for k in ("base",*keys)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for mth in np.unique(mo):
        start=int(mth.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==mth)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        pred["margins"][ev]=tr.fit(m,q,y,train,ev)
        for k,v in predict(a,b,train).items():
            e=yaux-v
            pred[k][ev]=tr.fit(np.c_[m,e.mean(1),abs(e).mean(1)],q,y,train,ev)
            u=acc[k];u[0]+=float(np.square(e[ev]).sum());u[1]+=int((np.where(abs(v[ev])>.33,np.sign(v[ev]),0)==yaux[ev]).sum());u[2]+=int(e[ev].size)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      auxiliary_next_body={k:dict(mse=v[0]/v[2],accuracy=v[1]/v[2],suffix_symbols=v[2]) for k,v in acc.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},
      changed_from_cross={k:int(((w>p)!=(pred["cross"]>p)).sum()) for k,w in pred.items() if k!="cross"},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
