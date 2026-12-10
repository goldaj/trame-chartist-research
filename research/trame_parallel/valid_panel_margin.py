"""A joint matched monthly placebo, including baseline margin strata."""
import json,sys
import numpy as np
def main(paths):
    ds=[np.load(f) for f in paths];assert len(ds)==4
    a=ds[0];t,y,p,q=[a[k] for k in ("t","y","prior","base")]
    assert len(t)==43800 and str(t[-1].astype("datetime64[s]"))<"2022"
    assert all(all(np.array_equal(a[k],b[k]) for k in ("t","y","prior","base")) for b in ds)
    ref=(q>p)
    flip=np.stack([(b["cross"]>p)!=ref for b in ds],axis=1)
    w=np.where(y,.5/y.sum(),.5/(~y).sum())*np.where(ref==y,-1,1)
    origin=t.astype("datetime64[s]")
    groups=(origin.astype("datetime64[M]").astype(int)*8+((t//3600)%24)//6*2+ref)
    groups=groups*5+np.digitize(np.abs(q-p),[.001,.003,.01,.03])
    ix=[np.flatnonzero(groups==g) for g in np.unique(groups)]
    rng=np.random.default_rng(20261210)
    sims=[]
    for j in range(199):
        perm=np.empty(len(y),int)
        for g in ix:perm[g]=np.roll(g,int(rng.integers(len(g))))
        if j==0:
            assert np.array_equal(flip.sum(0),flip[perm].sum(0))
            np.testing.assert_array_equal(flip.T.astype(int)@flip.astype(int),flip[perm].T.astype(int)@flip[perm].astype(int))
        sims.append((w@flip[perm]).max())
    stats=w@flip
    print(json.dumps(dict(n=len(y),groups=len(ix),mixed_groups=sum(bool((flip[g]!=flip[g[0]]).any()) for g in ix),base_ba=float(np.where(y,.5/y.sum(),.5/(~y).sum())[ref==y].sum()),
        observed=stats.tolist(),draws=len(sims),placebo_max_quantiles=np.quantile(sims,[.05,.5,.95]).tolist(),
        max_at_least_observed=int(sum(s>=stats.max() for s in sims))),indent=2,sort_keys=True))
if __name__=="__main__":main(sys.argv[1:])
