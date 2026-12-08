"""Compare time attribution of the same surviving signed movement."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
PROTOCOL="e8c68e3eaabe2f3622dfcc35e35a3055efbb80ee"
SEED=20261208

def reduce(r,fifo=False):
    lots=[];age=w=0.
    for i,x in enumerate(r):
        while lots and lots[-1][1]*x<0:
            j=0 if fifo else -1
            old,v=lots[j]
            n=min(abs(v),abs(x))
            age+=n*(i-old);w+=n
            oldabs=abs(v);newabs=abs(x)
            v=np.sign(v)*(oldabs-n);x=np.sign(x)*(newabs-n)
            if abs(v)<=1e-12:lots.pop(j)
            else:lots[j]=(old,v)
            if abs(x)<=1e-12:x=0.;break
        if abs(x)>1e-12:lots.append((i,x))
        assert np.isclose(sum(v for _,v in lots),sum(r[:i+1]),atol=1e-10)
    return lots,age/max(w,1e-14)
def features(r,fifo=False):
    x=[]
    for a in r:
        lots,w=reduce(a,fifo);i=len(a)-1
        z=np.array([i-k for k,_ in lots]);strength=abs(np.array([v for _,v in lots]))
        x.append([float(z@strength)/max(strength.sum(),1e-14)/16,
                  z.min()/16 if len(z) else 0,z.max()/16 if len(z) else 0,
                  len(z)/16,w/16])
    return np.array(x)
def check():
    check_source()
    a=np.array([2.,1.,-1.])
    assert reduce(a)[0]==[(0,2.)] and reduce(a,True)[0]==[(0,1.),(1,1.)]
    x=features(a[None,:]);y=features(a[None,:],True)
    assert x[0,0]!=y[0,0] and x[0,3]<y[0,3]
    np.testing.assert_allclose(features(a[None,:]*3),x)
    assert reduce(a[:2])[0]==[(0,2.),(1,1.)]

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    ix=np.r_[np.random.default_rng(SEED).permutation(15),15]
    c=features(r);f=features(r,True);w=features(r[:,ix])
    m=np.c_[r.sum(1)/np.maximum(abs(r).sum(1),1e-14),np.sign(r[:,-1]),
               np.clip(abs(r).mean(1),0,4)/4,np.clip(v.mean(1),0,4)/4]
    obs=dict(cross=np.c_[m,c],fifo=np.c_[m,f],shuffled=np.c_[m,w],margins=m)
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
      residual_age_changed_pct=float(100*(abs(c[adj,0]-f[adj,0])>1e-10).mean()),
      mean_survivor_age_hours={k:float(v[adj,0].mean()*16) for k,v in (("lifo",c),("fifo",f),("shuffled",w))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
