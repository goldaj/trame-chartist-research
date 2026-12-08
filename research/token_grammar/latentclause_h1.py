"""H1-541: decode direction through predicted next-clause distribution."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="f8fd6bca287521a55911bee395c480949ef37665"
def representation(a):
    s=np.round(a[:,:,3]-a[:,:,0],12).reshape(-1,4,4);d=abs(s).sum(2)
    return np.divide(s.sum(2),d,out=np.zeros_like(d),where=d>0)
def target(r,a):
    op,hi,lo,cl=np.moveaxis(r,-1,0)
    big=hi-lo>np.median(a[:,:,1]-a[:,:,2],axis=1)
    wick=(np.minimum(op,cl)-lo)>(hi-np.maximum(op,cl))
    return big.astype(int)*2+wick.astype(int)
def regress(x,c,q,y,trn,test):
    v=x[trn];mu=v.mean(0);u=v-mu;n=len(v)
    lab=np.eye(4)[c[trn]];fq=lab.mean(0)
    beta=np.linalg.solve(u.T@u+(.1*n)*np.eye(x.shape[1]),u.T@(lab-fq))
    pr=np.maximum(0,(x[test]-mu)@beta+fq)
    d=pr.sum(1,keepdims=True)
    pr=np.divide(pr,d,out=np.broadcast_to(fq,pr.shape).copy(),where=d>0)
    corr=(lab.T@(y[trn]-q[trn]))/(lab.sum(0)+128)
    return pr,fq,corr
def check():
    x=np.arange(100,dtype=float)[:,None]/100
    c=np.arange(100)%4;q=np.full(100,.5);y=c%2
    trn=np.arange(100)<40;test=~trn
    p,f,b=regress(x,c,q,y,trn,test)
    c[test]=(c[test]+1)%4;y[test]=17
    for u,v in zip((p,f,b),regress(x,c,q,y,trn,test)):np.testing.assert_equal(u,v)
    np.testing.assert_allclose(p.sum(1),1)
    assert np.isfinite(-np.log(np.clip(p[:,0],1e-12,1))).all()
    ts=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=ts[[55]]
    f,a=source(ts,x,o-tr.H1);x[55,3]=9;y,b=source(ts,x,o-tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-2*tr.H1);x=representation(a)
    k=np.minimum(np.searchsorted(ht,t),len(ht)-1);ok&=ht[k]==t
    c=target(np.log(hx[k,:4]),a)
    pred={k:q.copy() for k in ("base","cross","frequency","argmax","rotate","direct")}
    adj=np.zeros(len(t),bool);mo=tr.month(t);sym=np.zeros((len(t),4));ctl=np.zeros_like(sym)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        pr,f,corr=regress(x,c,q,y,train,ev);sym[ev]=pr;ctl[ev]=f
        for kn,v in (("cross",pr@corr),("frequency",f@corr),("argmax",corr[pr.argmax(1)]),("rotate",pr@np.roll(corr,1))):
            pred[kn][ev]=np.clip(q[ev]+.5*v,0,1)
        pred["direct"][ev]=tr.fit(x,q,y,train,ev)
    actual=c[adj];r=np.arange(adj.sum())
    aux={name:dict(accuracy=float((u[adj].argmax(1)==actual).mean()),
                   log_loss_nats=float(-np.log(np.clip(u[adj][r,actual],1e-12,1)).mean()))
         for name,u in (("fitted",sym),("frequency",ctl))}
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      auxiliary_type=aux,
      decisions_vs_frequency=int(((pred["cross"]>p)!=(pred["frequency"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
