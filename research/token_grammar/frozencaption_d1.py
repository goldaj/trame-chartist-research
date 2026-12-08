"""D1-620: training-only shared prefix codebook."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar.wickcaption_d1 import fields as local
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="bb78fbbeecba299213c62068c72ee28ce7892325"
def learn(x,train):
    b,w=(x[train]+1).transpose(1,0,2);eye=np.eye(3)
    y=eye[b[:,:12]];out={}
    for k,j in (("cross",0),("shift",3)):
        u=eye[np.roll(w[:,:12],j,axis=1)]
        z=np.einsum("ntw,ntb->wb",u,y)+.5
        out[k]=z/z.sum(1,keepdims=True)
    p=y.sum(axis=(0,1))+.5
    out["unconditional"]=np.broadcast_to(p/p.sum(),(3,3))
    return out
def fields(x,table):
    b,w=(x[:,:,12:]+1).transpose(1,0,2)
    f={};diag={}
    for k,v in table.items():
        z=v[w];bit=-np.log2(np.take_along_axis(z,b[...,None],axis=-1)[...,0])
        f[k]=np.c_[bit.mean(1),(bit*(b-1)).mean(1)]
        diag[k]=(bit,z.argmax(-1)==b)
    return f,diag
def check():
    z=np.tile(np.arange(16)%3-1,(3,2,1));train=np.array([True,True,False])
    c=learn(z,train)
    for v in c.values():np.testing.assert_allclose(v.sum(1),1)
    w=z.copy();w[~train]*=-1;w[train,:,12:]*=-1
    np.testing.assert_equal(learn(w,train),c)
    a,_=fields(z,c);q=np.full(3,.5);y=np.array([1.,0.,1.]);v=y.copy();v[~train]=1-v[~train]
    np.testing.assert_equal(tr.fit(a["cross"],q,y,train,~train),tr.fit(a["cross"],q,v,train,~train))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(fields(word(f),c),fields(word(g),c))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);i,ok=source(ht,hx,t-tr.DAY-2*tr.H1);x=word(i);b,z=x.transpose(1,0,2)
    m=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            z.mean(1),abs(z).mean(1),z[:,-4:].mean(1),abs(z[:,-4:]).mean(1)]
    loc,locd=local(x)
    keys=("cross","shift","unconditional","local")
    acc={k:[0.,0,0] for k in keys}
    pred={k:q.copy() for k in ("base",*keys)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for mth in np.unique(mo):
        start=int(mth.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==mth)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        f,di=fields(x,learn(x,train));f["local"]=loc["cross"];di["local"]=locd["cross"]
        for k in keys:
            pred[k][ev]=tr.fit(np.c_[m,f[k]],q,y,train,ev)
            bit,correct=di[k];a=acc[k];a[0]+=float(bit[ev].sum());a[1]+=int(correct[ev].sum());a[2]+=int(bit[ev].size)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      descriptive_encoding={k:dict(bits=v[0]/v[2],map_accuracy=v[1]/v[2],suffix_symbols=v[2]) for k,v in acc.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},
      changed_from_cross={k:int(((w>p)!=(pred["cross"]>p)).sum()) for k,w in pred.items() if k!="cross"},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
