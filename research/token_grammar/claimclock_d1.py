"""Read causal claims confirmed, rejected or expired by later candles."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
PROTOCOL="2f02b39fb5c3121e833c7bf18bba3cb6f52251e0"
SEED=20261208

def parse(r,v,fixed=False):
    live=age=0;closed=[]
    for i,(a,b) in enumerate(zip(r,v)):
        if not live:
            if abs(a)>=1 and b>=1.5:live=1 if a>0 else -1
            continue
        age+=1
        decision=(not fixed or age==3) and b>=1 and a!=0
        if decision:
            kind=(0 if a*live>0 else 2)+(live<0)
        elif age==3:kind=4
        else:continue
        closed.append((i,kind,age));live=age=0
    return closed,live,age

def features(r,v,fixed=False):
    xs=[];n=[];d=[]
    for a,b in zip(r,v):
        result,live,age=parse(a,b,fixed)
        count=np.bincount([e[1] for e in result],minlength=5)
        xs.append(np.r_[count/16,live,age/3]);n.append(len(result));d.append(sum(e[2] for e in result))
    return np.array(xs),(np.array(n),np.array(d))

def check():
    check_source()
    a=[2.,0.,.5,2.,-2.,2.,0.,0.,0.]
    b=[2.,0.,1.1,2.,1.5,2.,2.,2.,2.]
    p,s,age=parse(a[:2],b[:2]);assert not p and s==1 and age==1
    p,s,age=parse(a[:6],b[:6]);assert p==[(2,0,2),(4,2,1)] and s==1
    q,s,age=parse(a,b);assert q[:2]==p and q[2]==(8,4,3) and s==0
    assert parse(a,b,True)[0][0]==(3,0,3)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    ii=np.r_[np.random.default_rng(SEED).permutation(15),15]
    c,zc=features(r,v);f,zf=features(r,v,True);w,zw=features(r,v[:,ii])
    m=np.c_[np.sign(r).mean(1),np.sign(r[:,-1]),np.clip(abs(r).mean(1),0,4)/4,
               np.clip(v.mean(1),0,4)/4]
    obs=dict(cross=np.c_[m,c],fixed=np.c_[m,f],shuffled=np.c_[m,w],margins=m)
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
      event_counts={k:dict(n=int(v_[adj].sum()),mean_delay=float(d_[adj].sum()/max(1,v_[adj].sum())),
        confirmed=int(round(x_[adj,:2].sum()*16)),rejected=int(round(x_[adj,2:4].sum()*16)),
        expired=int(round(x_[adj,4].sum()*16)),open_at_origin=int((adj&(x_[:,5]!=0)).sum()))
         for k,x_,(v_,d_) in (("current",c,zc),("fixed",f,zf),("shuffled",w,zw))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
