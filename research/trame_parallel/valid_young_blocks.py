"""Block-bootstrap sensitivity of two historical reversed-word comparisons."""
from collections import defaultdict
import json
import sys
import numpy as np

def audit(path,arm,n):
    z=np.load(path);t,y,p,q=[z[k] for k in ("t","y","prior","base")]
    ds=t.astype("datetime64[s]")
    assert len(t)==len(np.unique(t))==n and str(ds[0]).startswith("2017") and str(ds[-1]).startswith("2021")
    assert y.dtype==bool
    ref=q>p;try_=z[arm]>p
    d=(try_==y).astype(int)-(ref==y).astype(int)
    day=(t-t[0])//86400
    vals={}
    for length in (7,14,30):
        g=day//length
        blocks=np.array([[(g==k).sum(),((g==k)&y).sum(),d[(g==k)&y].sum(),d[(g==k)&~y].sum()]
                         for k in np.unique(g)])
        assert np.all(blocks[:,0]>0) and blocks[:,0].sum()==n
        rng=np.random.default_rng(20261210)
        num,up,tp,tn=blocks[rng.integers(len(blocks),size=(1999,len(blocks)))].sum(axis=1).T
        assert np.all(up>0) and np.all(num>up)
        res=(tp/up+tn/(num-up))*.5
        vals[length]=dict(blocks=len(blocks),interval=np.quantile(res,[.025,.5,.975]).tolist(),positive=int((res>0).sum()))
    return dict(observed=float(.5*(d[y].mean()+d[~y].mean())),n=n,sensitivity=vals)

if __name__=="__main__":
    a,b=sys.argv[1:]
    print(json.dumps({"H1":audit(a,"reverse_short",43800),"D1":audit(b,"reverse_long",1826)},sort_keys=True,indent=2))
