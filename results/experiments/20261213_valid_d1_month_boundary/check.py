import hashlib, json, sys
from pathlib import Path
import numpy as np
p=Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
with np.load(p) as x:
    t,y,score,prior=[x[k].reshape(-1) for k in ("t","y","additive","prior")]
assert len(t)==1826 and t[0]==1483228800 and t[-1]<1640995200 and set(y)=={0,1}
assert np.all(np.diff(t)==86400)
correct=(score>prior)==y
ba=np.mean([correct[y==k].mean() for k in [0,1]])
assert round(100*ba,3)==54.521
month=lambda t:t.astype("datetime64[s]").astype("datetime64[M]")
a,b=month(t-86400),month(t)

def boot(months,seed):
    pool,g=np.unique(months,return_inverse=True)
    n=len(pool)
    den=np.array([np.bincount(g,weights=(y==k)) for k in (0,1)])
    obs=np.array([np.bincount(g,weights=((y==k)&correct)) for k in (0,1)])
    rng=np.random.default_rng(seed)
    rs=rng.integers(n,size=(20000,n))
    numer=obs[:,rs].sum(axis=-1)
    denom=den[:,rs].sum(axis=-1)
    assert np.all(denom>0)
    out=(100*numer/denom).mean(axis=0)
    return dict(blocks=n,smallest=int(den.sum(axis=0).min()), ci=np.quantile(out,[.025,.975]).tolist(),var=float(out.var(ddof=1)))

results={}
for seed in (20261213,20261214):
    x,y0=boot(a,seed),boot(b,seed)
    results[seed]=dict(origin=x,close=y0,var_ratio=y0["var"]/x["var"])
print(json.dumps({"changed_month":int((a!=b).sum()),"balanced_accuracy":float(ba),"results":results},indent=2))
