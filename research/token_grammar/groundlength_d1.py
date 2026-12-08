"""Compare causal common-ground clauses to duration-matched boundaries."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
from research.token_grammar.commonground_h1 import source as range_source,token as range_token
PROTOCOL="f3c300928dd5e9adead6f9144a9ef5e200ce61cd"
SEED=20261208

def lengths(cuts):
    return np.diff(np.r_[0,np.flatnonzero(cuts),len(cuts)]).tolist()

def features(r,lengthseq):
    out=[]
    for a,ll in zip(r,lengthseq):
        assert sum(ll)==16 and min(ll)>0
        pieces=np.split(a,np.cumsum(ll)[:-1])
        efficiency=np.array([v.sum()/max(abs(v).sum(),1e-14) for v in pieces])
        e=efficiency[:-1]
        disagree=float((e[1:]*e[:-1]<0).mean()) if len(e)>1 else 0
        out.append([(len(ll)-1)/16,ll[-1]/16,e.mean() if len(e) else 0,
                    e[-1] if len(e) else 0,disagree,efficiency[-1]])
    return np.asarray(out)

def check():
    check_source()
    c=np.zeros(16,bool);c[[2,5]]=True
    a=lengths(c);assert a==[2,3,11]
    r=np.array([[4.,-1.,-1.,.2,.2]+[1.]*11])
    x=features(r,[a]);y=features(r,[[3,2,11]])
    np.testing.assert_equal(x[:,[0,1,5]],y[:,[0,1,5]])
    assert x[0,2]!=y[0,2] and x[0,4]!=y[0,4]
    t=np.arange(75)*tr.H1;h=np.tile([10.,11.,9.,10.4,1.],(75,1));o=t[[55]]
    f=range_source(t,h,o);h[56:,:4]*=10
    for v,w in zip(f,range_source(t,h,o)):np.testing.assert_equal(v,w)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    lo,hi,_,k=range_source(ht,hx,t-tr.DAY-2*tr.H1)
    lo2,hi2,_,k2=range_source(ht,hx,t-2*tr.DAY-2*tr.H1);ok&=k&k2
    lens=[lengths(s) for s in range_token(lo,hi)[1]]
    stale=[lengths(s) for s in range_token(lo2,hi2)[1]]
    rev=[a[:-1][::-1]+a[-1:] for a in lens]
    assert all(sorted(a[:-1])==sorted(b[:-1]) and a[-1]==b[-1] for a,b in zip(lens,rev))
    c=features(r,lens);f=features(r,rev);w=features(r,stale)
    m=np.c_[np.sign(r).mean(1),np.sign(r[:,-1]),np.clip(abs(r).mean(1),0,4)/4,
               np.clip(v.mean(1),0,4)/4]
    obs=dict(cross=np.c_[m,c],matched=np.c_[m,f],stale=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,v_ in obs.items(): pred[kn][ev]=tr.fit(v_,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v_[~adj],q[~adj]) for v_ in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      identical_duration_order_pct=float(100*np.mean([a==b for a,b,z in zip(lens,rev,adj) if z])),
      avg_closed=float(16*c[adj,0].mean()),avg_open_age=float(16*c[adj,1].mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
