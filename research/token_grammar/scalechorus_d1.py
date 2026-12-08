"""Close intraday clauses at multiscale consensus or a fixed time limit."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
PROTOCOL="62d5caa5fca02b206fec1eee295d6d7adaa5c5b2"
SEED=20261208

def consensus(r,three=True):
    s=[np.sign(sum(r[-k:])) for k in ((1,2,4) if three else (2,4))]
    return s[0]!=0 and all(a==s[0] for a in s)

def closure(r,three=True):
    cuts=[];begin=0
    for i in range(1,len(r)+1):
        age=i-begin
        if age>=4 and (consensus(r[begin:i],three) or age==8):
            cuts.append(i);begin=i
    return cuts

def features(r,three=True,stale=None):
    rows=[];stats=[]
    for j,a in enumerate(r):
        c=closure(a if stale is None else stale[j],three)
        z=np.split(a,c);e=lambda v:sum(v)/max(sum(abs(v)),1e-14)
        k=[e(v) for v in z[:-1]]
        flags=[consensus(v) for v in z[:-1]]
        rows.append([len(k)/16,len(z[-1])/8,np.mean(flags) if k else 0,
                     np.mean(k) if k else 0,k[-1] if k else 0,e(z[-1])])
        stats.append([len(k),sum(flags),sum(len(v)<8 for v in z[:-1])])
    return np.array(rows),np.array(stats)

def check():
    check_source()
    a=np.array([2.,2.,2.,-1.])
    assert not closure(a) and closure(a,False)==[4]
    b=np.array([1.,-1.]*4)
    assert closure(b[:7])==[] and closure(b)==[8]
    c=np.r_[a,b,np.ones(4)]
    assert [i for i in closure(c) if i<=8]==closure(c[:8])
    assert features(b[:7][None,:])[0][0,1]>0

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    r2,_,valid2=source(ht,hx,t-2*tr.DAY);ok&=valid2
    c,zc=features(r);f,zf=features(r,False);w,zw=features(r,stale=r2)
    m=np.c_[np.sign(r).mean(1),np.sign(r[:,-1]),np.clip(abs(r).mean(1),0,4)/4,
               np.clip(v.mean(1),0,4)/4]
    obs=dict(cross=np.c_[m,c],two_scales=np.c_[m,f],stale=np.c_[m,w],margins=m)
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
      boundaries={k:dict(n=int(v_[adj,0].sum()),confirmed=int(v_[adj,1].sum()),
        non_consensus=int((v_[adj,0]-v_[adj,1]).sum()),early=int(v_[adj,2].sum()),
        windows_with_open=int((adj&(x_[:,1]>0)).sum())) for k,x_,v_ in
        (("current",c,zc),("two_scales",f,zf),("stale",w,zw))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
