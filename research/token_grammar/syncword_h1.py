"""Synchronization token: propagate every plausible initial pressure state."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.jointletter_h1 import encode,check as check_source
from research.token_grammar.typepile_h1 import align
PROTOCOL="6bea722d7ab435158947539d80efefea1be62761"
SEED=20261208

def automaton(w):
    n,k=w.shape
    lower=np.full(n,-3);upper=np.full(n,3);zero=np.zeros(n,int);first=np.full(n,-1)
    for i,s in enumerate(w.T):
        lower=np.clip(lower+s,-3,3);upper=np.clip(upper+s,-3,3);zero=np.clip(zero+s,-3,3)
        first[(first<0)&(lower==upper)]=i
        assert np.all(lower<=zero) and np.all(zero<=upper)
        assert not np.any((first>=0)&(lower!=upper))
    return np.c_[(lower+upper)/6,(upper-lower)/6,np.where(first>=0,(k-1-first)/k,0),zero/3],first

def check():
    check_source()
    w=np.array([[2,2,2,-2,-2,-2],[2,-2,2,-2,2,-2]])
    a,f=automaton(w);np.testing.assert_equal(f,[2,-1]);assert a[0,1]==0<a[1,1]
    z=np.broadcast_to(np.arange(-3,4),(len(w),7)).copy()
    for u in w.T:z=np.clip(z+u[:,None],-3,3)
    np.testing.assert_equal((z[:,0]+z[:,-1])/6,a[:,0])
    np.testing.assert_equal((z[:,-1]-z[:,0])/6,a[:,1])
    np.testing.assert_equal(z[:,3]/3,a[:,3])
    t=np.arange(20)*tr.H1;o=t[[18]];v=np.arange(20)%10;known=np.ones(20,bool)
    a,aa=align(t,v,known,o);v[18:]=-10;b,bb=align(t,v,known,o)
    assert aa.all() and bb.all();np.testing.assert_equal(a,b)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);z,good=encode(ht,hx[:,3],hx[:,4])
    l,ok=align(ht,z,good,t-tr.H1);s=np.sign(l//2-2);k=l%2
    ix=np.r_[np.random.default_rng(SEED).permutation(11),11]
    w=s*(1+k)
    x,c=automaton(w);f,u=automaton(w[:,ix])
    m=np.c_[s.mean(1),w.mean(1)/2,k.mean(1),s[:,-1],w[:,-1]/2]
    obs=dict(cross=np.c_[m,x],zero=np.c_[m,x[:,3]],permuted=np.c_[m,f],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for kn,r in obs.items(): pred[kn][ev]=tr.fit(r,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      synchronized={k:int((adj&(z>=0)).sum()) for k,z in (("current",c),("permuted",u))},
      mean_nonzero_age_hours={k:float(12*z[adj&(f_>=0),2].mean()) for k,z,f_ in (("current",x,c),("permuted",f,u))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
