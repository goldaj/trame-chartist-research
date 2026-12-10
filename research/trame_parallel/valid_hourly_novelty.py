"""Audit whether newer heads contribute nonredundant directional repairs."""
import json
import sys
import numpy as np

def audit(paths):
    ds=[np.load(f) for f in paths]
    a=ds[0];t,y,p,q=[a[k] for k in ("t","y","prior","base")]
    assert len(ds)==5 and len(t)==43800 and np.array_equal(np.unique(np.diff(t),return_counts=True),[[3600,90000],[43798,1]])
    assert str(t[0].astype("datetime64[s]")).startswith("2017")
    assert str(t[-1].astype("datetime64[s]")).startswith("2021")
    assert all(all(np.array_equal(a[k],b[k]) for k in ("t","y","prior","base")) for b in ds)
    assert y.dtype==bool
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    ref=q>p;wrong=ref!=y;marg=np.abs(q-p)
    v=np.stack([z["cross"] for z in ds])
    flips=(v>p)!=ref
    old=flips[:3].any(0);extended=flips.any(0)
    region=extended&~old
    summarize=lambda f:dict(n=int(f.sum()),repairs=int((f&wrong).sum()),
                            oracle=float(w[~wrong|f].sum()),
                            median_margin=float(np.median(marg[f])) if f.any() else None)
    base=float(w[~wrong].sum())
    mean=float(w[(v.mean(0)>p)==y].sum())
    return dict(n=len(t),base=base,mean_five=mean,old=summarize(old),extended=summarize(extended),
                new_region=summarize(region),unique_for_each_new=[summarize(flips[j]&~np.delete(flips,j,0).any(0)) for j in (3,4)])

if __name__=="__main__":print(json.dumps(audit(sys.argv[1:]),sort_keys=True,indent=2))
