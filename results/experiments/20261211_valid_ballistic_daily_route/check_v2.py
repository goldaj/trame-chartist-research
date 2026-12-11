"""Audit; runner is a pinned D1-1116 copy adding two same-mask controls."""
import sys,json,numpy as np
from pathlib import Path
from importlib.machinery import SourceFileLoader
p=Path(sys.argv[1]);p.mkdir(parents=True,exist_ok=True)
SourceFileLoader("matched_d1",sys.argv[2]).load_module().run(p)
z=np.load(p/"private_predictions.npz")
date=z["t"].astype("datetime64[s]");assert date.max()<np.datetime64("2022-01-01")
y=z["y"].astype(bool);month=date.astype("datetime64[M]");year=date.astype("datetime64[Y]").astype(str)
prior=z["prior"];base=z["base"];front=z["route_front"];assert len(y)==1826
assert np.sum((base>prior)!=(front>prior))==55
rng=np.random.default_rng(59)
def test(p,q,sel):
 m=month[sel];yy=y[sel];aa=(p[sel]>prior[sel])==yy;bb=(q[sel]>prior[sel])==yy; d=aa.astype(int)-bb
 _,g=np.unique(m,return_inverse=True)
 p0=np.bincount(g,weights=(~yy)*d);p1=np.bincount(g,weights=yy*d)
 n0=np.bincount(g,weights=~yy);n1=np.bincount(g,weights=yy)
 b=rng.integers(0,len(n0),size=(12000,len(n0)))
 draw=(p0[b].sum(1)/n0[b].sum(1)+p1[b].sum(1)/n1[b].sum(1))/2
 return dict(delta=float((p0.sum()/n0.sum()+p1.sum()/n1.sum())/2),ci95=np.quantile(draw,[.025,.975]).tolist(),fixes=int((d==1).sum()),spoils=int((d==-1).sum()))
all_=np.ones(len(y),bool)
a={k:test(front,z[k],all_) for k in ("base","route_joint","route_first_hit","route_histogram","route_duration")}
a["leave_one_year_out"]={k:test(front,base,year!=k) for k in np.unique(year)}
(p/"audit.json").write_text(json.dumps(a,sort_keys=True,indent=2))
