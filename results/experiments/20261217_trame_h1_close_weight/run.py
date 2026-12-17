"""Training-only close fragility audit using the held-out historical monitor, not the reserve."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

root, bank = map(Path, sys.argv[1:3])
assert hashlib.sha256(bank.read_bytes()).hexdigest() == "a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
at = lambda yr: int(np.datetime64(f"{yr}-01-01", "s").astype(int))
parts = []
for yr in (2018, 2019, 2020, 2021):
    raw = pd.read_csv(root / "input" / f"BTCUSD_bitstamp_1min_{yr}.csv.gz", usecols=["datetime_utc","close"])
    ts = pd.to_datetime(raw.pop("datetime_utc"), utc=True).astype("int64").to_numpy() // 10**9
    assert np.all(np.diff(ts)>0) and at(yr)<=ts[0]<=ts[-1]<at(yr+1)
    parts.append(pd.Series(raw.close.to_numpy(), index=ts))
cl = pd.concat(parts)
with np.load(bank) as z:
    t, y, cut, prior = [z[k] for k in ("t","y","cut","prior")]
assert t.max() < at(2022)
keep = t >= at(2019)
t, y, cut, prior = [a[keep] for a in (t,y,cut,prior)]
def logit(p):
    p=np.clip(p,1e-8,1-1e-8)
    return np.log(p/(1-p))
score = logit(cut)-logit(prior)
train,mon = t<at(2020),t>=at(2020)
assert mon.sum()==17520 and np.all(t[mon]%3600==0)
left=t[train,None]-3600-60*np.arange(1,6)
right=t[train,None]-60*np.arange(1,6)
def prices(t):
    return cl.reindex(t.ravel()).to_numpy().reshape(t.shape)
p,q=prices(left),prices(right)
assert np.isfinite(p).all() and np.isfinite(q).all()
assert np.array_equal(q[:,0]>p[:,0],y[train])
fragile=(np.median(q,axis=1)>np.median(p,axis=1))!=y[train]
weights=np.where(fragile,.25,1.)
shuffle=weights.copy()
rng=np.random.default_rng(171239)
months=t[train].astype("datetime64[s]").astype("datetime64[M]")
for m in np.unique(months):
    i=np.flatnonzero(months==m)
    shuffle[i]=rng.permutation(shuffle[i])
small=np.abs(np.log(q[:,0]/p[:,0]))<.0005
arms={"uniform":np.ones(train.sum()),"fragile":weights,"permuted":shuffle,"amplitude":np.where(small,.25,1.)}
x=score[:,None]
scaler=StandardScaler().fit(x[train])
def predict(w):
    model=LogisticRegression(C=1.,max_iter=1000).fit(scaler.transform(x[train]),y[train],sample_weight=w/w.mean())
    return model.predict(scaler.transform(x[mon]))
preds={"CUT":cut[mon]>prior[mon],**{k:predict(w) for k,w in arms.items()}}
b=preds["CUT"]; y=y[mon]; t=t[mon]
def ba(p,q):
    return float((p[q].mean()+(~p[~q]).mean())/2)
day=t//86400
_,idx=np.unique(day,return_inverse=True)
weights=np.where(y,.5/y.sum(),.5/(~y).sum())
rng=np.random.default_rng(171239)
draw=rng.integers(0,max(idx)+1,size=(1000,max(idx)+1))
def metrics(p):
    change=p!=b
    correct=p==y
    delta=correct.astype(int)-(b==y)
    cell=np.stack([np.bincount(idx,weights=(delta*(y==cls)),minlength=max(idx)+1) for cls in (True,False)])
    den=np.stack([np.bincount(idx,weights=(y==cls),minlength=max(idx)+1) for cls in (True,False)])
    ci=np.quantile((cell[:,draw].sum(-1)/den[:,draw].sum(-1)).mean(0),[.025,.975])
    return dict(ba=ba(p,y),versus_cut=float(np.dot(weights,delta)),
                ci=[float(x) for x in ci], changes=int(change.sum()),
                repairs=int((change&correct).sum()),harms=int((change&~correct).sum()),
                annual=[ba(p[t<at(2021)],y[t<at(2021)]),ba(p[t>=at(2021)],y[t>=at(2021)])])
print(json.dumps(dict(train=int(train.sum()),monitor=int(mon.sum()),fragile=int(fragile.sum()),small=int(small.sum()),rows={k:metrics(p) for k,p in preds.items()}),indent=2))
