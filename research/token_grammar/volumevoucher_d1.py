"""Consume each activity credit at most once to close a price-shock clause."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
PROTOCOL="24f2766368f53cfe601e29e56b0e585b1b6adb4e"
SEED=20261208

def parse(r,v,maxage):
    active=[];closed=[];orphan=[]
    for i,(a,b) in enumerate(zip(r,v)):
        active=[j for j in active if i-j<=maxage]
        if b>=1.5:active.append(i)
        if abs(a)<1.5:continue
        side=1 if a>0 else -1
        if active:closed.append((i,active.pop(0),side))
        else:orphan.append((i,side))
    return active,closed,orphan

def features(r,v,maxage):
    xs=[];n=[];wait=[]
    for a,b in zip(r,v):
        active,m,o=parse(a,b,maxage)
        d=sum(t-j for t,j,s in m);n.append(len(m));wait.append(d)
        xs.append([sum(s>0 for _,_,s in m)/16,sum(s<0 for _,_,s in m)/16,
                   sum(s>0 for _,s in o)/16,sum(s<0 for _,s in o)/16,
                   d/(2*max(1,len(m))),len(active)/16,
                   m[-1][2] if m and m[-1][0]==len(a)-1 else 0])
    return np.array(xs),(np.array(n),np.array(wait))

def check():
    check_source()
    r=[0,2,-2,2,0,0,0,-2,0];v=[2,2,0,0,2,0,0,0,2]
    a,m,o=parse(r,v,2)
    assert a==[8] and m==[(1,0,1),(2,1,-1)] and o==[(3,1),(7,-1)]
    assert parse(r[:4],v[:4],2)[1]==m and parse(r[:1],v[:1],2)==([0],[],[])
    assert parse(r,v,0)[1]==[(1,1,1)]

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    ii=np.r_[np.random.default_rng(SEED).permutation(15),15]
    c,zc=features(r,v,2);f,zf=features(r,v,0);w,zw=features(r,v[:,ii],2)
    m=np.c_[(abs(r)>=1.5).mean(1),(v>=1.5).mean(1),np.sign(r).mean(1),
               np.sign(r[:,-1]),np.clip(v.mean(1),0,4)/4]
    obs=dict(cross=np.c_[m,c],instant=np.c_[m,f],shuffled=np.c_[m,w],margins=m)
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
      matching={k:dict(pairs=int(v_[adj].sum()),mean_delay=float(d_[adj].sum()/max(1,v_[adj].sum())),
        orphan=int(round(x_[adj,2:4].sum()*16)),open_at_origin=int((adj&(x_[:,5]>0)).sum()))
         for k,x_,(v_,d_) in (("current",c,zc),("instant",f,zf),("shuffled",w,zw))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
