"""Shared calendar resampling across four frozen H1 edit variants."""
from pathlib import Path
import numpy as np
import sys,json

def run(paths):
    with np.load(paths[0]) as a,np.load(paths[1]) as b:
        for k in ("t","y","prior","base"):np.testing.assert_equal(a[k],b[k])
        t,y,prior=(a[k] for k in ("t","y","prior"))
        assert len(t)==43800 and t.max()<1640995200
        pdata=np.array([a["base"],a["cross"],a["front_short"],b["cross"],b["front_short"]])
    decide=pdata>prior;correct=decide==y
    names=("free_long","free_short","band_long","band_short")
    me=np.unique(t.astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)[1]
    m=int(me.max()+1)
    ct=np.array([[np.bincount(me,weights=((y==v)&z),minlength=m) for v in (0,1)] for z in correct])
    dn=np.array([np.bincount(me,weights=(y==v),minlength=m) for v in (0,1)])
    score=(ct.sum(2)/dn.sum(1)).mean(1)
    assert abs(score[0]-.5571427244616225)<1e-12
    diff=score[1:]-score[0]
    draws=np.random.default_rng(20261210).integers(m,size=(6000,m))
    rates=(ct[:,:,draws].sum(3)/dn[:,draws].sum(2)).mean(1)
    delta=rates[1:]-rates[0]
    dq=float(np.quantile(np.max(delta-diff[:,None],axis=0),.95))
    same={"long":int((decide[1]==decide[3]).sum()),"short":int((decide[2]==decide[4]).sum())}
    return dict(n=len(t),months=m,draws=draws.shape[0],equal_decisions=same,
                gains=dict(zip(names,map(float,diff))),
                simultaneous_lower=dict(zip(names,map(float,diff-dq))))
if __name__=="__main__":
    print(json.dumps(run(list(map(Path,sys.argv[1:]))),sort_keys=True,indent=2))
