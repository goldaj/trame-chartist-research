"""TRAME WORLD: fixed one-bit margin-credit release pulse, exploratory."""
import sys,json
from pathlib import Path
from hashlib import sha256
import numpy as np
from research.token_grammar import triscope as tr
PULSE=.02
def stamp(x):
    return int(np.datetime64(x[:19],"s").astype("int64"))
def pulse(t,release):
    idx=np.searchsorted(release,t,side="right")-1
    k=np.maximum(idx,0)
    return idx,(idx>=0)&(t-release[k]>=0)&(t-release[k]<86400)
def check():
    j,ok=pulse(np.array([9,10,19,20,20+86400]),np.array([10,20]))
    np.testing.assert_equal(j,[-1,0,0,1,1]);np.testing.assert_equal(ok,[0,1,1,1,0])
def one(dt,key,r,signs,n):
    t,y,p,q=(dt[x] for x in ("t","y","prior",key))
    assert len(t)==n and t.max()<tr.END and y.dtype==bool
    idx,ok=pulse(t,r)
    active=idx[ok];assert (active>0).all() and len(set(active))==20
    weights=np.where(y,.5/y.sum(),.5/(~y).sum())
    pred=q>p;ref=pred==y;ans={}
    for name,val in dict(contemporary=signs[active],lag=signs[active-1],calendar_up=np.ones(len(active)),calendar_down=-np.ones(len(active))).items():
        z=q.copy();z[ok]=np.clip(q[ok]+PULSE*val,0,1);u=z>p
        d=(u==y).astype(int)-ref.astype(int)
        unit=np.array([d[idx==i][ok[idx==i]].mean() for i in np.unique(active)])
        rng=np.random.default_rng(625);bounds=np.quantile(rng.choice(unit,(4096,len(unit))).mean(1),[.025,.975])
        ans[name]=dict(ba=float(weights@(u==y)),changes=int((u!=pred).sum()),gains=int((d>0).sum()),harms=int((d<0).sum()),unit_gain=int((unit>0).sum()),unit_harm=int((unit<0).sum()),unit_mean=float(unit.mean()),unit_bootstrap=bounds.tolist())
    return dict(n=len(t),active=int(ok.sum()),n_issues=len(set(active)),reference=float(weights@ref),arms=ans)
def main(p):
    check();m=json.loads(p.read_bytes());assert len(m["rows"])==36
    r=np.array([stamp(v["availableUtc"]) for v in m["rows"]]);signs=np.sign([v["growth"] for v in m["rows"]])
    assert (np.diff(r)>0).all() and r[-1]<tr.END
    x,h=tr.hourly(Path("."),54);y,d=tr.daily_record(Path("."),38)
    return dict(manifest_sha=sha256(p.read_bytes()).hexdigest(),h1_reference_sha=h,d1_reference_sha=d,h1=one(x,"cut",r,signs,43800),d1=one(y,"additive",r,signs,1826))
if __name__=="__main__":print(json.dumps(main(Path(sys.argv[1])),indent=2,sort_keys=True))
