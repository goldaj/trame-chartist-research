import datetime as dt, json, hashlib, sys
from pathlib import Path
import numpy as np
x=Path(sys.argv[1])
assert hashlib.sha256(x.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
with np.load(x,allow_pickle=False) as f:
    t,y,a,b,h=(f[k].ravel() for k in ("t","y","additive","daily","prior"))
t=t.astype("int64");y=y.astype(bool)
assert t.size==1826 and np.all(t%86400==0) and np.all(np.diff(t)==86400)
for p in (a,b,h): assert np.all((p>=0)&(p<=1))
date=[dt.datetime.fromtimestamp(int(i),dt.timezone.utc) for i in t]
year=np.array([q.year for q in date])
assert set(year)==set(range(2017,2022))
m=(year-2017)*12+np.array([q.month-1 for q in date])
rng=np.random.default_rng(20261214)
ix=np.concatenate([rng.integers(12,size=(4096,12))+i*12 for i in range(5)],axis=1)
dn=np.bincount(m)[ix].sum(axis=1)
def ba(v):
    q=v>h
    return float((q[y].mean()+(~q[~y]).mean())/2)
def out(w):
    p=a+w*(b-a)
    delta=(p-y)**2-(a-y)**2
    cost=w*((b-y)**2-(a-y)**2); div=w*(1-w)*(a-b)**2
    assert np.allclose(delta,cost-div)
    flip=(a>h)!=(p>h)
    return dict(accuracy=ba(p),Brier=float(((p-y)**2).mean()),loss=float(delta.mean()),cost=float(cost.mean()),div=float(div.mean()),
       ci95=np.quantile(np.bincount(m,weights=delta)[ix].sum(axis=1)/dn,[.025,.975]).tolist(),
       by_year={str(i):float(delta[year==i].mean()) for i in range(2017,2022)},
       repairs=int((flip&((p>h)==y)).sum()),harms=int((flip&((a>h)==y)).sum()))
print(json.dumps({str(w):out(w) for w in (0.,.25,.5,1.)},indent=2))
