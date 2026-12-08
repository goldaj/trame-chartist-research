"""Chronological pilot for intrahour flow acceleration after audit H1-545."""
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar import flowhalves_h1 as f
from research.token_grammar.wickchoir import summary

PROTOCOL="c1c31a6d673dab6809d95b99551c443ea7c3b396"
def describe(r,h):
    if None in r or h is None or f.totals(r)[:3]!=list(h[:3]):return None
    v0,a0,_,p0=f.totals(r[:30]);v1,a1,_,p1=f.totals(r[30:])
    if min(v0,v1)==0:return None
    v=v0+v1
    return (2*(a0+a1)/v-1,v1/v,(p0+p1)/v,2*(a1*v0-a0*v1)/(v0*v1),(p1*v0-p0*v1)/(v0*v1))
def join(t,g):
    a=t-3*tr.H1;b=a-tr.DAY
    ok=np.array([i in g and j in g for i,j in zip(a,b)])
    z=np.array([g.get(i,(0,)*5) for i in a])
    lag=np.array([g.get(j,(0,)*5)[3] for j in b])
    return z,lag,ok
def check():
    f.check()
    v=(2,0,1,2);w=(2,2,1,2)
    a=[v]*30+[w]*30
    assert describe(a,(120,60,60,0))==(0,.5,1,2,0)
    assert describe(a[:-1]+[None],(120,60,60,0)) is None
    g={tr.DAY:(0,)*5,0:(0,)*5};t=np.array([tr.DAY+3*tr.H1])
    before=join(t,g);g[int(t[0]-tr.H1)]=(1,)*5
    assert before[2].all()
    np.testing.assert_equal(before,join(t,g))
def run(out):
    check();g={};pins={}
    for year in range(2017,2022):
        lo=int(datetime(year,11,1,tzinfo=timezone.utc).timestamp())*1000;hi=lo+720*f.H
        m,ms=f.load(Path("binance_minute_5"),"1m",year,lo,hi)
        h,hs=f.load(Path("crossvenue02"),"1h",year,lo,hi)
        pins[year]=(ms,hs)
        for k in range(lo,hi,f.H):
            z=describe([m.get(s) for s in range(k,k+f.H,f.M)],h.get(k))
            if z is not None:g[k//1000]=z
    assert len(g)==3586
    folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    z,lag,ok=join(t,g);m=z[:,:3]
    obs=dict(cross=np.c_[m,z[:,3]],color=np.c_[m,z[:,4]],lag=np.c_[m,lag],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t);folds={}
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if not ev.any():continue
        folds[str(d)]=[int(train.sum()),int(ev.sum())]
        if train.sum()<720:continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      audit_implementation_sha256=sha256(Path(f.__file__).read_bytes()).hexdigest(),binance=pins,
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),folds=folds,
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred) if adj.any() else None,
      on_support=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}) if adj.any() else None)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
