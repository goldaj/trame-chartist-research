"""Audit whether already frozen forecasts can be profitably switched, in principle only."""
import json,sys
import numpy as np
from research.token_grammar.wickchoir import summary
def audit(paths,n):
    ds=[np.load(p) for p in paths]
    a=ds[0]
    for b in ds[1:]:
        assert all(np.array_equal(a[k],b[k]) for k in ("t","y","prior","base"))
    t,y,p,q=(a[k] for k in ("t","y","prior","base"))
    assert len(t)==len(np.unique(t))==n and str(t[-1].astype("datetime64[s]"))<"2022"
    v=np.stack([z["cross"] for z in ds])
    vs=v>p; reg=q>p; flip=vs!=reg
    k=flip.sum(0);assert np.array_equal(vs.sum(0)>=2,np.where(k>=2,~reg,reg))
    oracle=(reg==y)|(k>0)
    ba=lambda hit:float(.5*(hit[y].mean()+hit[~y].mean()))
    mix=v.mean(0)
    sums=summary(t,y,p,{"base":q,"cross":mix})
    majority=vs.sum(0)>=2
    return dict(n=n,flip_count=np.bincount(k,minlength=4).tolist(),oracle_ba=ba(oracle),
      majority_ba=ba(majority==y),mean=sums,
      oracle_repair_now=int(((k>0)&(reg!=y)).sum()),
      mean_flip=int(((mix>p)!=reg).sum()),members_ba=[ba(w==y) for w in vs])
if __name__=="__main__":
    print(json.dumps({"H1":audit(sys.argv[1:4],43800),"D1":audit(sys.argv[4:7],1826)},sort_keys=True,indent=2))
