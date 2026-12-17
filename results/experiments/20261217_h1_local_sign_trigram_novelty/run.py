"""Closed-hour sign phrase novelty relative to earlier minutes using the held-out historical monitor, not the reserve."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler

root, bank = map(Path, sys.argv[1:3])
assert hashlib.sha256(bank.read_bytes()).hexdigest() == "a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
at = lambda yr: int(np.datetime64(f"{yr}-01-01", "s").astype(int))
parts = []
for yr in (2018, 2019, 2020, 2021):
    raw = pd.read_csv(root / "input" / f"BTCUSD_bitstamp_1min_{yr}.csv.gz", usecols=["datetime_utc","close","volume"])
    ts = pd.to_datetime(raw.pop("datetime_utc"), utc=True).astype("int64").to_numpy() // 10**9
    assert np.all(np.diff(ts)>0) and at(yr)<=ts[0]<=ts[-1]<at(yr+1)
    parts.append(raw.set_axis(ts))
cl = pd.concat(parts)
with np.load(bank) as z:
    t, y, cut, prior = [z[k] for k in ("t","y","cut","prior")]
assert t.max() < at(2022)
keep = t >= at(2019)
t, y, cut, prior = [a[keep] for a in (t,y,cut,prior)]
grid=t[:,None]-18000-60+60*np.arange(241)
r0=cl.reindex(grid.ravel())
price=r0.close.to_numpy().reshape(-1,241)
vol=r0.volume.to_numpy().reshape(-1,241)[:,1:]
assert np.isfinite(price).all() and (price>0).all() and np.isfinite(vol).all()
returns=np.diff(np.log(price),axis=1)
def logit(p):
    p=np.clip(p,1e-8,1-1e-8)
    return np.log(p/(1-p))
score = logit(cut)-logit(prior)
train,mon = t<at(2020),t>=at(2020)
assert mon.sum()==17520 and np.all(t[mon]%3600==0)
# Encode occupied three-minute phrases of negative, flat and positive
# signs. Compare the latest closed hour to a dictionary from the three
# preceding hours. A fixed historical permutation keeps exact one-symbol
# counts but changes order; the latest hour itself is not permuted.
T=(np.sign(returns)+1).astype(int)
past=T[:,:180]
now=T[:,180:]
def triples(M):
    return M[:,:-2]*9+M[:,1:-1]*3+M[:,2:]
future_words=triples(now)
freq=np.sign(returns[:,180:]).mean(1)
def make(M):
    w=triples(M)
    counts=np.ones((len(M),27),dtype=float)
    np.add.at(counts,(np.arange(len(M))[:,None],w),1)
    surprise=np.log(counts.sum(1,keepdims=True))-np.log(np.take_along_axis(counts,future_words,axis=1))
    u=surprise.mean(1)
    s=((now[:,2:]-1)*surprise).mean(1)
    return np.column_stack((freq,freq*score,u,s,s*score))
perm=np.random.default_rng(81528).permutation(180)
X={"latest_sign_mix":np.column_stack((freq,freq*score)),
   "ordered_history":make(past),
   "permuted_history":make(past[:,perm])}
def predict(x):
    sx=StandardScaler().fit(x[train])
    a=sx.transform(x[train])
    def obj(b):
        z=score[train]+a@b
        return float(np.mean(np.logaddexp(0,z)-y[train]*z)+.05*np.dot(b,b)),a.T@(expit(z)-y[train])/len(z)+.1*b
    opt=minimize(obj,np.zeros(a.shape[1]),method="BFGS",jac=True)
    assert opt.success
    return score[mon]+sx.transform(x[mon])@opt.x>0
preds={"CUT":cut[mon]>prior[mon],**{k:predict(v) for k,v in X.items()}}
b=preds["CUT"]; y=y[mon]; t=t[mon]
def ba(p,q):
    return float((p[q].mean()+(~p[~q]).mean())/2)
day=t//86400
_,idx=np.unique(day,return_inverse=True)
weights=np.where(y,.5/y.sum(),.5/(~y).sum())
rng=np.random.default_rng(172050)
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
print(json.dumps(dict(train=int(train.sum()),monitor=int(mon.sum()),rows={k:metrics(p) for k,p in preds.items()}),indent=2))
