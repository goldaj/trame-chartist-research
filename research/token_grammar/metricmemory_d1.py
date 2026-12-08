"""Soft analog residuals with a frozen fold-local comparison metric."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickfalsefriend_d1 import encode,check as check_source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="e99c2d4c9d4546438400c7d5db0de3550d839076"
def metric(x):
    mu=x.mean(0);sd=np.maximum(1.,x.std(0));u=(x-mu)/sd
    cov=u.T@u/len(u);eye=np.eye(u.shape[1])
    out=[]
    for inv in (np.linalg.inv(cov+.05*eye),np.diag(1/(np.diag(cov)+.05)),eye):
        out.append((inv,max(1e-12,2*np.trace(inv@cov))))
    return mu,sd,u,out
def kernel(x,z,y,q,qe):
    mu,sc,u,learned=metric(x);v=(z-mu)/sc;r=y-q
    agg={};eff={}
    for name,(inv,bw) in zip(("cross","diagonal","euclid"),learned):
        d=(v@inv*v).sum(1)[:,None]+(u@inv*u).sum(1)-2*(v@inv)@u.T
        d=np.maximum(d,0)/bw
        w=np.exp(-.5*(d-d.min(1,keepdims=True)))
        w/=w.sum(1,keepdims=True)
        agg[name]=np.clip(qe+.5*(w@r),0,1);eff[name]=1/(w**2).sum(1)
    agg["uniform"]=np.clip(qe+.5*r.mean(),0,1)
    return agg,eff
def check():
    check_source()
    x=np.arange(100,dtype=float).reshape(50,2)/50
    y=np.arange(50)%2; q=np.full(50,.5)
    obs,eff=kernel(x[:30],x[30:],y[:30],q[:30],q[30:])
    xc=x.copy();xc[-1]*=15;f,e=kernel(xc[:30],xc[30:],y[:30],q[:30],q[30:])
    for k in obs:np.testing.assert_equal(obs[k][:-1],f[k][:-1])
    for k in eff: assert (eff[k]<=30+1e-12).all()
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.DAY-2*tr.H1);m,z,_=encode(a)
    x=np.c_[m,z]
    pred={k:q.copy() for k in ("base","cross","diagonal","euclid","uniform","ridge")}
    adj=np.zeros(len(t),bool);mo=tr.month(t);en={k:[] for k in ("cross","diagonal","euclid")}
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        pred["ridge"][ev]=tr.fit(x,q,y,train,ev)
        a,b=kernel(x[train],x[ev],y[train],q[train],q[ev])
        for k,v in a.items():pred[k][ev]=v
        for k,v in b.items():en[k].extend((v/train.sum()).tolist())
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      effective_train_fraction_median={k:float(np.median(v)) for k,v in en.items()},
      changed_vs_diagonal=int(((pred["cross"]>p)!=(pred["diagonal"]>p)).sum()),
      changed_vs_uniform=int(((pred["cross"]>p)!=(pred["uniform"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
