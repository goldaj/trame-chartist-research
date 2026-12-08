"""D1-556: venue echo after opposed hourly return signs."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.s3r_exotic.binance_full import MONTHS,load_month
from research.token_grammar.wickchoir import read,summary
PROTOCOL="c9a61e7c791fc02acff1c15c241a24a1c9f230b9"
def path(pool,t):
    x=np.array([[pool.get(int(i-j*tr.H1),np.nan) for j in range(24,-1,-1)] for i in t])
    ok=np.isfinite(x).all(1)&(x>0).all(1)
    return np.sign(np.diff(np.where(ok[:,None],x,1),axis=1)),ok
def encode(a,b):
    opposite=a*b<0
    close=opposite[:,:-1]&(a[:,1:]*b[:,1:]>0)
    z=a[:,1:];w=z.copy()
    for i,mask in enumerate(close):
        w[i,mask]=np.roll(z[i,mask],1)
    def marks(v):
        bs=close&(a[:,:-1]==v);bn=close&~bs
        return np.c_[bs.mean(1),bn.mean(1),(bs*v).mean(1),(bn*v).mean(1)]
    m=np.c_[a.mean(1),b.mean(1),opposite.mean(1),close.mean(1)]
    return m,marks(z),marks(w),close
def check():
    a=np.array([[1,1,-1,-1,1]])
    b=np.array([[-1,1,1,-1,1]])
    m,x,w,c=encode(a,b)
    assert c.sum()==2 and x[0,0]==.5 and w[0,0]==0.
    _,y,_,_=encode(b,a)
    np.testing.assert_equal(y[:,[1,0,3,2]],x)
    p={j*tr.H1:100+j for j in range(32)}
    t=np.array([27*tr.H1]);v=path(p,t)
    p[28*tr.H1]=10
    for i,j in zip(v,path(p,t)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);pool=dict(zip(ht,hx[:,3]));bb={}
    pins=json.loads(Path("exotic629/a/metrics.json").read_text())["binance_sources"]
    for month in MONTHS:
        info,v=load_month(Path("crossvenue02"),month,False);assert info==pins[month]
        assert not bb.keys()&v.keys();bb.update(v)
    o=t-tr.DAY-2*tr.H1
    a,aa=path(pool,o);b,ab=path(bb,o);ok=aa&ab
    m,seq,shift,closes=encode(a,b)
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
      resolutions=int(closes[adj].sum()),days_at_least_one=int(closes[adj].any(1).sum()),
      binance_checksums_fingerprint=sha256(json.dumps(pins,sort_keys=True).encode()).hexdigest(),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}),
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
