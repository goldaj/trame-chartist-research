"""Frozen fully observed daily phrases from adjacent Ward merges."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
PROTOCOL="a87ca1829b5bfdc916c53f6851cc6c60f3356142"

def merge(r):
    s=[(1,float(x)) for x in r]
    while len(s)>2:
        cost=[(a*b/(a+b))*(p/a-q/b)**2 for (a,p),(b,q) in zip(s,s[1:])]
        j=int(np.argmin(cost));(a,p),(b,q)=s[j:j+2]
        s[j:j+2]=[(a+b,p+q)]
    return s[0][0]

def vec(r,cut):
    n=np.arange(r.shape[1]);m=n[None,:]<cut[:,None]
    before=(r*m).sum(1)/cut; after=(r*~m).sum(1)/(r.shape[1]-cut)
    d=after-before;frac=cut/r.shape[1]
    energy=(r*r).mean(1)
    return np.c_[frac,np.clip(d,-8,8)/8,
                 frac*(1-frac)*d*d/np.maximum(energy,1e-14)]

def check():
    check_source()
    r=np.r_[np.ones(6),-np.ones(10)]; q=np.resize([1.,-1.],16)
    assert merge(r)==6 and merge(r*7)==6
    f=vec(r[None],np.array([6]));g=vec(q[None],np.array([6]))
    assert f[0,2]>g[0,2] and f[0,1]<0
    assert merge(np.zeros(16))==15

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,_,ok=source(ht,hx,t-tr.DAY)
    cuts=np.array([merge(row) for row in r])
    ix=np.r_[np.random.default_rng(20261207).permutation(15),15]
    marg=np.c_[np.clip(r.sum(1),-12,12)/12,np.clip(abs(r).mean(1),0,4)/4,
               np.clip(r[:,-1],-4,4)/4]
    obs=dict(cross=np.c_[marg,vec(r,cuts)],fixed=np.c_[marg,vec(r,np.full(len(t),8))],
             shuffled=np.c_[marg,vec(r[:,ix],cuts)],margins=marg)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for k,f in obs.items(): pred[k][ev]=tr.fit(f,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      cuts_histogram_hours=dict(zip(map(str,range(1,16)),np.bincount(cuts[adj],minlength=16)[1:].tolist())),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
