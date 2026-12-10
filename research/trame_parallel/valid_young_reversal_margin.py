"""Descriptive placebo for gains from reversed visible words."""
import json
import sys
import numpy as np

def audit(path,kind,arm,n):
    z=np.load(path)
    t,y,p,q=[z[k] for k in ("t","y","prior","base")]
    ds=t.astype("datetime64[s]")
    assert len(t)==len(np.unique(t))==n and str(ds[0]).startswith("2017") and str(ds[-1]).startswith("2021")
    assert y.dtype==bool
    ref=q>p;v=z[arm]>p;f=v!=ref;pr=z["cross"]>p
    calendar=ds.astype("datetime64[M]").astype(int)
    phase=(t//3600%24)//6 if kind=="H1" else np.zeros(n,int)
    margin=np.digitize(np.abs(q-p),[.001,.003,.01,.03])
    strata=(calendar*8+phase*2+ref)*5+margin
    groups=[np.flatnonzero(strata==s) for s in np.unique(strata)]
    weights=np.where(y,.5/y.sum(),.5/(~y).sum())*np.where(ref==y,-1,1)
    rng=np.random.default_rng(20261210)
    observed=weights@f
    sims=[]
    for j in range(199):
        g=np.empty(len(y),bool)
        for ix in groups:g[ix]=np.roll(f[ix],int(rng.integers(len(ix))))
        assert g.sum()==f.sum()
        sims.append(weights@g)
    return dict(observed_gain=float(observed),main_gain=float(weights@(ref!=pr)),flips=int(f.sum()),
                placebo_at_least=int(sum(s>=observed for s in sims)),draws=len(sims),
                mixed=int(sum(f[ix].any() and not f[ix].all() for ix in groups)),
                quantiles=np.quantile(sims,[.05,.5,.95]).tolist())

if __name__=="__main__":
    a,b=sys.argv[1:]
    print(json.dumps({"H1":audit(a,"H1","reverse_short",43800),"D1":audit(b,"D1","reverse_long",1826)},sort_keys=True,indent=2))
