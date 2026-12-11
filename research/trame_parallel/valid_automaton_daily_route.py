"""Paired audit of already fitted D1-1091; no refit."""
import json,sys
from pathlib import Path
import numpy as np
P=Path("experiments-local/automaton_reset_orientation_d1_1091")
def compare(a,b,y,m,year):
    da=a==y;db=b==y
    hits=da.astype(np.int16)-db.astype(np.int16)
    def score(sel):
        return float(.5*(hits[sel&y].mean()+hits[sel&~y].mean()))
    ix=np.unique(m,return_inverse=True)[1]
    den=np.stack([np.bincount(ix,weights=~y),np.bincount(ix,weights=y)],axis=1)
    num=np.stack([np.bincount(ix,weights=hits*(~y)),np.bincount(ix,weights=hits*y)],axis=1)
    take=np.random.default_rng(20261211).integers(len(den),size=(12000,len(den)))
    rep=(num[take].sum(1)/den[take].sum(1)).mean(1)
    return dict(delta=score(np.ones(len(y),bool)),ci95=np.quantile(rep,[.025,.975]).tolist(),lower_38_comparisons=float(np.quantile(rep,.05/38)),corrected=int((da&~db).sum()),spoiled=int((~da&db).sum()),exclude_year={str(x):score(year!=x) for x in np.unique(year)})
def main():
    a=np.load(P/"a/private_predictions.npz");b=np.load(P/"b/private_predictions.npz")
    assert a.files==b.files
    for s in a.files:np.testing.assert_equal(a[s],b[s])
    assert len(a['t'])==1826 and a['t'].max()<1640995200
    day=a["t"].astype("datetime64[s]")
    m=day.astype("datetime64[M]");year=day.astype("datetime64[Y]").astype(int)+1970;y=a["y"].astype(bool)
    names=("route_front","route_masked","route_best_only","route_duration","route_histogram","cross","base")
    want={k:a[k]>a['prior'] for k in names}
    checks={k:compare(want["route_front"],want[k],y,m,year) for k in names if k!="route_front"}
    changed=int((want["route_front"]!=want["base"]).sum())
    return dict(n=len(y),months=len(np.unique(m)),checks=checks,changed=changed,fit=False)
if __name__=="__main__":print(json.dumps(main(),indent=2,sort_keys=True))




