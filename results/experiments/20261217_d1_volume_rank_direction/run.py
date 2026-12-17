"""Daily hourly volume-rank and direction audit using the held-out historical monitor, not the reserve."""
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
with np.load(bank) as a:
    h = hashlib.sha256()
    for k in a.files:
        h.update(k.encode())
        h.update(a[k].tobytes())
    assert h.hexdigest() == "9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
at = lambda yr: int(np.datetime64(f"{yr}-01-01", "s").astype(int))
parts=[]
for yr in (2018,2019,2020,2021):
    raw=pd.read_csv(root/"input"/f"BTCUSD_bitstamp_1min_{yr}.csv.gz",usecols=["datetime_utc","close","volume"])
    ts=pd.to_datetime(raw.pop("datetime_utc"),utc=True).astype("int64").to_numpy()//10**9
    assert np.all(np.diff(ts)>0) and at(yr)<=ts[0]<=ts[-1]<at(yr+1)
    parts.append(raw.set_axis(ts))
cl=pd.concat(parts)
with np.load(bank) as z:
    t, y, cut, prior = [z[k] for k in ("t","y","additive","prior")]
assert t.max() < at(2022)
keep = t >= at(2019)
t, y, cut, prior = [a[keep] for a in (t,y,cut,prior)]
frame=cl.reindex((t[:,None]-172800-60+60*np.arange(1441)).ravel())
p=frame.close.to_numpy().reshape(-1,1441)
assert np.isfinite(p).all() and (p>0).all()
volume=frame.volume.to_numpy().reshape(-1,1441)[:,1:].reshape(-1,24,60).sum(2)
assert np.isfinite(volume).all() and (volume>=0).all()
def logit(p):
    p=np.clip(p,1e-8,1-1e-8)
    return np.log(p/(1-p))
score = logit(cut)-logit(prior)
train,mon = t<at(2020),t>=at(2020)
assert mon.sum()==731 and np.all(t[mon]%86400==0)
R=np.diff(np.log(p[:,::60]),axis=1)
dn=np.maximum(np.abs(R).sum(1),1e-12)
base=R.sum(1)/dn
v=np.argsort(np.argsort(volume,axis=1,kind="stable"),axis=1,kind="stable").astype(float)/23-.5
def feats(W):
    a=(R*W).sum(1)/dn
    return np.column_stack((base,base*score,a,a*score))
X={"price_only":np.column_stack((base,base*score)),
   "aligned":feats(v),"rotated":feats(np.roll(v,7,axis=1)),
   "magnitude_matched":feats(np.argsort(np.argsort(np.abs(R),axis=1,kind="stable"),axis=1,kind="stable")/23-.5)}
def predict(x):
    sx=StandardScaler().fit(x[train])
    a=sx.transform(x[train])
    def obj(b):
        v=score[train]+a@b
        return float(np.mean(np.logaddexp(0,v)-y[train]*v)+.05*np.dot(b,b)),a.T@(expit(v)-y[train])/len(v)+.1*b
    opt=minimize(obj,np.zeros(a.shape[1]),method="BFGS",jac=True)
    assert opt.success
    return score[mon]+sx.transform(x[mon])@opt.x>0
preds={"TWIN":cut[mon]>prior[mon],**{k:predict(v) for k,v in X.items()}}
b=preds["TWIN"]; y=y[mon]; t=t[mon]
def ba(p,q):
    return float((p[q].mean()+(~p[~q]).mean())/2)
day=t//604800
_,idx=np.unique(day,return_inverse=True)
weights=np.where(y,.5/y.sum(),.5/(~y).sum())
rng=np.random.default_rng(172039)
draw=rng.integers(0,max(idx)+1,size=(1000,max(idx)+1))
def metrics(p):
    change=p!=b
    correct=p==y
    delta=correct.astype(int)-(b==y)
    cell=np.stack([np.bincount(idx,weights=(delta*(y==cls)),minlength=max(idx)+1) for cls in (True,False)])
    den=np.stack([np.bincount(idx,weights=(y==cls),minlength=max(idx)+1) for cls in (True,False)])
    ci=np.quantile((cell[:,draw].sum(-1)/den[:,draw].sum(-1)).mean(0),[.025,.975])
    return dict(ba=ba(p,y),versus_twin=float(np.dot(weights,delta)),
                ci=[float(x) for x in ci], changes=int(change.sum()),
                repairs=int((change&correct).sum()),harms=int((change&~correct).sum()),
                annual=[ba(p[t<at(2021)],y[t<at(2021)]),ba(p[t>=at(2021)],y[t>=at(2021)])])
print(json.dumps(dict(train=int(train.sum()),monitor=int(mon.sum()),rows={k:metrics(p) for k,p in preds.items()}),indent=2))
