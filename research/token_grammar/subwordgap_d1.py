"""D1-456: causal skip-gram distance chosen by earlier displacement mass."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="aaa6f10efa5e3dd45de6d73f0998251220e82604"
def border(p):
    z=abs(p)
    return np.where(z[:,:4].sum(1)>=z[:,4:8].sum(1),1,3)
def clauses(s,k):
    q=np.sign(s[:,8:]);out=np.zeros((len(s),3))
    for j in (1,2,3):
        a,b=q[:,:-j],q[:,j:];f=(k==j)
        out[f]=np.c_[(a*b).mean(1),((a==b)&(a!=0)).mean(1),((a==0)|(b==0)).mean(1)][f]
    return np.c_[k/3,out]
def encode(a):
    s=np.round(a[:,:,3]-a[:,:,0],12);p=np.sign(s)
    m=np.c_[p[:,:8].mean(1),p[:,8:].mean(1),(p[:,:8]==0).mean(1),(p[:,8:]==0).mean(1)]
    return s,m
def check():
    a=np.array([[2,-2,2,-2,1,-1,1,-1]+[1.,-1.,1.,-1.,1.,-1.,1.,-1.]])
    b=a.copy();b[:,:8]=a[:,4:8].tolist()[0]+a[:,:4].tolist()[0]
    assert a[:,:8].sum()==b[:,:8].sum() and border(a)[0]==1 and border(b)[0]==3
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
    z,w,f=clauses(x,k),clauses(x,j),clauses(x,np.full(len(t),2))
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
      fraction_short={n:float((v[adj]==1).mean()) for n,v in (("current",k),("lag",j))},
      mean_long_type=float((k[adj]==3).mean()),
      decisions_vs_fixed=int(((pred["cross"]>p)!=(pred["fixed"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
