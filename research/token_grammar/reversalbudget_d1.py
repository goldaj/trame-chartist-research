"""D1-564: exact minimum-cardinality deletion certificate."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="33692155e1aad6ed8271ca834e6152a5d3cfcda3"
def certificate(x):
    n=x.shape[1];total=np.round(x.sum(1),12);signed=x*np.sign(total[:,None])
    strong=np.argsort(-np.maximum(signed,0.),axis=1,kind="stable")
    chrono=np.argsort(signed<=0,axis=1,kind="stable")
    crossing=np.round(np.take_along_axis(np.maximum(signed,0),strong,axis=1).cumsum(1)-abs(total[:,None]),12)>0
    k=np.where(crossing.any(1),crossing.argmax(1)+1,0)
    return total,k,strong,chrono
def encode(x):
    b=np.round(x[:,:,3]-x[:,:,0],12)
    total,k,best,old=certificate(b);weight=np.maximum(abs(b).sum(1),1e-14)
    used=np.arange(16)[None,:]<k[:,None]
    def fields(order):
        loc=(order*used).sum(1)/np.maximum(k,1)/15
        span=np.where(k>0,(np.where(used,order,-1).max(1)-np.where(used,order,16).min(1))/15,0)
        mass=(abs(np.take_along_axis(b,order,axis=1))*used).sum(1)/weight
        return np.c_[loc,span,mass]
    remainder=np.round(total-(np.take_along_axis(b,old,axis=1)*used).sum(1),12)
    witness_flip=(np.sign(remainder)*np.sign(total))<0
    m=np.c_[total/weight,np.sign(b).mean(1),np.sign(b[:,-1]),k>0,k/16]
    return m,fields(best),fields(old),k,witness_flip
def check():
    x=np.array([[3.,3.,-2.],[-1.,0.,1.],[1.,2.,3.]])
    assert certificate(x)[1].tolist()==[2,0,0]
    x=np.array(np.unravel_index(np.arange(3**5),[3]*5)).T-1
    t,got,_,_=certificate(x)
    mask=np.array(np.unravel_index(np.arange(2**5),[2]*5)).T
    feasible=(np.sign(t[:,None]-x@mask.T)*np.sign(t[:,None]))<0
    expect=np.where(feasible.any(1),np.where(feasible,mask.sum(1)[None,:],6).min(1),0)
    np.testing.assert_equal(got,expect)
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]];f,a=source(t,x,o-2*tr.H1);x[54:,:4]*=10;g,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    m,seq,shift,k,wit=encode(x)
    obs=dict(cross=np.c_[m,seq],rotate=np.c_[m,shift],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==month)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in obs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      minimum_budget_counts=np.bincount(k[adj],minlength=17).tolist(),
      witness_flips=int(wit[adj].sum()),
      different_words=int((seq[adj]!=shift[adj]).any(1).sum()),
      changed_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
