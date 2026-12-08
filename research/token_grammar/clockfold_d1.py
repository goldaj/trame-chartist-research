"""D1-452: causal metric switched by prefix alternation."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="3bb87c15f5e58865f735638742cb4f4e067386e9"
def border(p):
    s=np.sign(p[:,:8])
    return np.where((s[:,:-1]*s[:,1:]<0).sum(1)>=4,3,5)
def clauses(s,k):
    cut=np.arange(8)[None,:]<k[:,None]
    u=s[:,8:]
    def rel(v):
        d=abs(v).sum(1)
        return np.divide(v.sum(1),d,out=np.zeros(len(v)),where=d>0)
    return np.c_[k/8,rel(u*cut),rel(u*~cut)]
def encode(a):
    op,hi,lo,cl=np.moveaxis(a,-1,0);s=np.round(cl-op,12)
    z=abs(s)/np.maximum(hi-lo,1e-14);p=np.sign(s)
    m=np.c_[p[:,:8].mean(1),p[:,8:].mean(1),z[:,:8].mean(1),z[:,8:].mean(1)]
    return s,m
def check():
    a=np.array([[1,-1]*4+[1.,1.,-1.,1.,1.,1.,-1.,1.]])
    b=a.copy();b[:,:8]=[1,1,1,1,-1,-1,-1,-1]
    assert a[:,:8].sum()==b[:,:8].sum() and border(a)[0]==3 and border(b)[0]==5
    assert (clauses(a,border(a))!=clauses(a,border(b))).any()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);lag,lk=source(ht,hx,end-tr.DAY);ok&=lk
    x,m=encode(a);prev,_=encode(lag);k=border(x);j=border(prev)
    z,w,f=clauses(x,k),clauses(x,j),clauses(x,np.full(len(t),4))
    obs=dict(cross=np.c_[m,z],lag=np.c_[m,w],fixed=np.c_[m,f],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      boundary_different_vs_lag=int((k[adj]!=j[adj]).sum()),
      fraction_short={n:float((v[adj]==3).mean()) for n,v in (("current",k),("lag",j))},
      mean_absolute_ratio_difference=float(abs(z[adj,1]-z[adj,2]).mean()),
      decisions_vs_fixed=int(((pred["cross"]>p)!=(pred["fixed"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
