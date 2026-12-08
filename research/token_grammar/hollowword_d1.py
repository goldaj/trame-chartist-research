"""D1-435: non-contiguous words, keeping the durations of past silence."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="7d937e336f2011e5c9c0c50efd6c5768aedca3c3"
def word(b):
    pos=np.flatnonzero(abs(b[8:])>np.median(abs(b[:8])))
    s=np.sign(b[8:][pos]);g=np.diff(pos)
    c=s[1:]*s[:-1]
    m=np.array([len(pos)/8,s.mean() if len(s) else 0,s[-1] if len(s) else 0,
        c.mean() if len(c) else 0,(7-pos[-1])/8 if len(pos) else 1])
    def pack(v):
        return np.array([(v*c).mean(),(v*s[1:]).mean(),v[-1]*c[-1]])/8 if len(v) else np.zeros(3)
    return m,pack(g),pack(np.roll(g,1)),pack(np.full(len(g),g.mean()) if len(g) else g)
def fit_token(a):
    s=np.round(a[:,:,3]-a[:,:,0],12)
    return tuple(np.array(x) for x in zip(*(word(b) for b in s)))
def check():
    a=np.ones(16);a[8:]=0;a[[8,10,15]]=[2,-2,-2]
    m,z,w,l=word(a);assert not np.array_equal(z,w)
    a[10]=0;a[13]=-2
    b,k,_,_=word(a);np.testing.assert_equal(m,b);assert np.any(k!=z)
    a[8:]=0
    assert word(a)[0][-1]==1 and not word(a)[1].any()
    a[12]=2;assert word(a)[0][0]==1/8 and not word(a)[1].any()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.DAY-2*tr.H1);m,z,w,l=fit_token(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],uniform=np.c_[m,l],margins=m)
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
      letters_mean=float(m[adj,0].mean()*8),without_interval=int((m[adj,0]<2/8).sum()),
      different_words_vs_rotation=int(np.any(z[adj]!=w[adj],axis=1).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
