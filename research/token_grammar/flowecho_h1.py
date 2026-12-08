"""Chronological pilot for intrahour flow acceleration after audit H1-545."""
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar import flowhalves_h1 as f
from research.token_grammar.wickchoir import summary

PROTOCOL="f38c45cddac1ac018645cf5a14019c33a7f072c0"
def coupling(a,p):
    return ((a*p).mean(),((a!=0)&(p!=0)).mean())
def describe(r,h):
    if None in r or h is None or f.totals(r)[:3]!=list(h[:3]):return None
    if min(f.totals(r[:30])[0],f.totals(r[30:])[0])==0:return None
    v,b,_,p0=f.totals(r)
    a=np.sign([2*x[1]-x[0] for x in r[:-1]])
    p=np.sign([x[3] for x in r])
    pe=p[1:]
    return (2*b/v-1,p0/v,a.mean(),pe.mean(),(a!=0).mean(),(pe!=0).mean(),
            *coupling(a,pe),*coupling(a,np.roll(pe,13)),*coupling(a,p[:-1]))
def join(t,g):
    a=t-3*tr.H1
    ok=np.array([i in g for i in a])
    z=np.array([g.get(i,(0,)*12) for i in a])
    return z,ok
def check():
    f.check()
    a=np.where(np.arange(59)<23,1,-1)
    assert coupling(a,a)[0]==1 and coupling(a,np.roll(a,13))[0]<1
    g={0:(0,)*12};t=np.array([3*tr.H1])
    before=join(t,g);g[int(t[0]-tr.H1)]=(1,)*12
    assert before[1].all()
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
    z,ok=join(t,g);m=z[:,:6]
    obs=dict(cross=np.c_[m,z[:,6:8]],rotate=np.c_[m,z[:,8:10]],sync=np.c_[m,z[:,10:12]],margins=m)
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
      changed_word_vs_rotate=int((z[adj,6:8]!=z[adj,8:10]).any(1).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred) if adj.any() else None,
      on_support=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}) if adj.any() else None)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
