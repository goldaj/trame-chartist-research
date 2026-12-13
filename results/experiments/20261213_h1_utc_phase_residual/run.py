from hashlib import sha256
from pathlib import Path
import json
import sys
import numpy as np

def analyze(t,y,p,q):
    h=3600
    assert len(t)==43800 and np.all(np.diff(t)>0)
    assert t.max()<np.datetime64("2022-01-01","s").astype("int64")
    lag=np.arange(1,8)*24
    r=y.astype(float)-q
    delta={}
    ok=np.ones(len(t),bool)
    for k,j in (("same",lag),("away",lag+12),("recent",np.arange(2,9))):
        want=t[:,None]-h*j
        i=np.searchsorted(t,want)
        has=(t[i]==want).all(axis=1)
        assert np.all(t[i[has]]<=t[has,None]-2*h)
        # Exact response of one valid row to arbitrary later residual values.
        row=np.flatnonzero(has)[100]
        fake=np.where(t>=t[row]-h,999.,r)
        assert np.array_equal(fake[i[row]],r[i[row]])
        ok &= has
        delta[k]=r[i].mean(1)
    y=y.astype(bool)
    _,g=np.unique((t-h).astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)
    bs=np.random.default_rng(20261213).integers(g.max()+1,size=(2000,g.max()+1))
    denom=np.array([np.bincount(g,weights=y==c)[bs].sum(1) for c in (0,1)])
    assert np.all(denom>0)
    base=q>p
    def score(w):
        d=w>p
        z=(d==y).astype(int)-(base==y).astype(int)
        by=np.array([np.bincount(g,weights=z*(y==c))[bs].sum(1) for c in (0,1)])
        return dict(ba_pct=float(100*((~d[~y]).mean()+d[y].mean())/2),
            brier=float(np.mean((w-y)**2)),repair=int((z==1).sum()),harm=int((z==-1).sum()),
            delta_pp_CI95=np.quantile(100*(by/denom).mean(0),[.025,.975]).tolist())
    out={"n":len(t),"common":int(ok.sum()),"cut":score(q)}
    for k,v in delta.items():
        w=q.copy();w[ok]=np.clip(w[ok]+.5*v[ok],0,1)
        out[k]=score(w)
    return out

if __name__=="__main__":
    f=Path(sys.argv[1])
    assert sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(f,allow_pickle=False) as a:
        print(json.dumps(analyze(*(a[k] for k in ("t","y","prior","cut"))),indent=2))
