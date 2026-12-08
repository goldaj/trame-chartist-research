"""D1-432: require body and wick magnitude to confirm the same typed change."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="ce2c78d03c5741c057ad32c52f4d4eaa0e299621"
def pair(a,b):
    return np.where(a==b,a,0)
def pack(x):
    return np.c_[x[:,:4].mean(1),x[:,4:].mean(1),x[:,-1]]
def fit_token(a):
    op,hi,lo,cl=np.moveaxis(a,-1,0)
    b=np.round(abs(cl-op),12);w=np.round(hi-lo-abs(cl-op),12)
    s=np.sign(b[:,8:]-b[:,:8]);t=np.sign(w[:,8:]-w[:,:8])
    z=pair(s,t);v=pair(s,np.roll(t,2,axis=1));l=np.sign(s+t)
    m=np.c_[s.mean(1),t.mean(1),np.sign(np.round(cl[:,-1]-op[:,-1],12))]
    return m,pack(z),pack(v),pack(l),z,v
def check():
    s=np.array([[1,-1,0,1,-1,1,1,0]])
    t=np.array([[1,1,-1,0,-1,0,1,0]])
    np.testing.assert_equal(pair(s,t),[[1,0,0,0,-1,0,1,0]])
    assert t.mean()==np.roll(t,2,axis=1).mean() and np.any(pair(s,t)!=pair(s,np.roll(t,2,axis=1)))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
    for u,v in zip(fit_token(f),fit_token(y)):np.testing.assert_equal(u,v)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.DAY-2*tr.H1);m,z,w,l,actual,rotated=fit_token(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],relaxed=np.c_[m,l],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      neutral_fraction={k:float((v[adj]==0).mean()) for k,v in (("current",actual),("rotate",rotated))},
      different_words_vs_rotation=int(np.any(z[adj]!=w[adj],axis=1).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
