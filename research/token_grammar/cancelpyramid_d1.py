"""D1-701: orient the telescoping cancellation mass."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.rotationshelter_d1 import gather
from research.token_grammar.wickchoir import read,summary
PROTOCOL="30166fa3ebcfe18c913a27651999f6c40d5df8fb"
def pyramid(z):
    x=z.copy();u=[];v=[];s=[]
    vol=abs(z).sum(1)
    def div(x):return np.divide(x,vol,out=np.zeros_like(vol),where=vol>0)
    while x.shape[1]>1:
        L=x[:,::2];R=x[:,1::2]
        x=L+R;mass=abs(L)+abs(R)-abs(x)
        u.append(div(mass.sum(1)))
        v.append(div((np.sign(x)*mass).sum(1)))
        s.append(np.sign(x).mean(1))
    u=np.stack(u,1)
    np.testing.assert_allclose(u.sum(1),div(vol-abs(x[:,0])),atol=1e-14)
    return u,np.stack(v,1),np.stack(s,1)
def fields(x):
    z=np.diff(np.log(x),axis=1)
    den=abs(z).sum(1,keepdims=True)
    net=z.reshape(-1,4,8).sum(2)
    norm=np.divide(net,den,out=np.zeros_like(net),where=den>0)
    u,v,s=pyramid(z);base=np.c_[u,norm.sum(1),norm]
    _,rot,_=pyramid(np.roll(z,1,1))
    return dict(cross=np.c_[base,v],rotated=np.c_[base,rot],signs=np.c_[base,s],margins=base)
def check():
    a=np.array([[1.,-1.,1.,-1.]]);b=np.array([[1.,1.,-1.,-1.]])
    u,v,s=pyramid(a);uu,vv,ss=pyramid(b)
    np.testing.assert_equal(u,[[1.,0.]]);np.testing.assert_equal(uu,[[0.,1.]])
    z=np.array([[3.,-1.,-2.,1.]])
    u,v,s=pyramid(z);uu,vv,ss=pyramid(-z)
    np.testing.assert_equal(u,uu);np.testing.assert_equal(v,-vv)
    t=np.arange(100)*tr.H1;x=np.arange(100)+10;o=t[[75]]-2*tr.H1
    f,a=gather(t,x,o,33);x[74:]*=10;g,b=gather(t,x,o,33)
    assert a.all() and b.all();np.testing.assert_equal(f,g)
    for k,v in fields(f).items():np.testing.assert_equal(v,fields(g)[k])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    x,ok=gather(ht,hx[:,3],end,33);fs=fields(x)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      mean_cancellation_by_scale=fs['cross'][adj,:5].mean(0).tolist(),
      changed_vs_cross={k:int(np.sum((w>p)!=(pred['cross']>p))) for k,w in pred.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


