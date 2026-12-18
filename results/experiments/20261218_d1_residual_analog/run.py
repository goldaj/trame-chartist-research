"""BTC J+1 causal historical analogs for TWIN errors; see frozen PROTOCOL.md."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler

root, bank=map(Path,sys.argv[1:3])
with np.load(bank) as a:
 h=hashlib.sha256()
 for k in a.files:
  h.update(k.encode());h.update(a[k].tobytes())
 assert h.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
 t,y,twin,prior=[a[k] for k in ("t","y","additive","prior")]
at=lambda yr:int(np.datetime64(f"{yr}-01-01","s").astype(int))
assert t.max()<at(2022) and (t%86400==0).all()
parts=[]
for yr in range(2017,2022):
 a=pd.read_csv(root/"input"/f"BTCUSD_bitstamp_1min_{yr}.csv.gz",usecols=["datetime_utc","close"])
 ts=pd.to_datetime(a.pop("datetime_utc"),utc=True).astype("int64").to_numpy()//10**9
 assert (np.diff(ts)>0).all() and at(yr)<=ts[0]<=ts[-1]<at(yr+1)
 parts.append(a.close.set_axis(ts))
cl=pd.concat(parts)
grid=t[:,None]-172860+3600*np.arange(25)
assert (grid.max(1)==t-86460).all()
P=cl.reindex(grid.ravel()).to_numpy().reshape(-1,25)
valid=np.isfinite(P).all(1)&(P>0).all(1)
omitted=int((~valid).sum())
t,y,twin,prior,P=[a[valid] for a in (t,y,twin,prior,P)]
tr=t<at(2020); te=~tr
R=np.diff(np.log(P),axis=1)
from scipy.spatial.distance import cdist
def logit(p):
 p=np.clip(p,1e-8,1-1e-8)
 return np.log(p/(1-p))
score=logit(twin)-logit(prior)
assert t[0]<t[-1] and np.all(np.diff(t)>0)
activity=np.abs(R).sum(1)
shape=np.divide(R,activity[:,None],out=np.zeros_like(R),where=activity[:,None]>0)
common=np.c_[np.log1p(100*activity),R.sum(1),score]
X={"ordered":np.c_[common,shape],"ranks":np.c_[common,np.sort(shape,axis=1)],"score":score[:,None]}
assert np.allclose(np.sort(shape,axis=1).sum(1),shape.sum(1))
resid=y.astype(float)-expit(score)
qidx=np.flatnonzero(te)
origin=t[qidx]-86400
def predict(x,frozen):
 z=StandardScaler().fit(x[tr]).transform(x)
 D=cdist(z[qidx],z,metric="sqeuclidean")
 obs=t[qidx]-86400
 learn=t[None,:]<=obs[:,None]
 if frozen:learn &= tr[None,:]
 assert np.all(learn.sum(1)>=32)
 D[~learn]=np.inf
 ids=np.argsort(D,axis=1,kind="stable")[:,:32]
 assert (t[ids]<=obs[:,None]).all()
 if frozen: assert tr[ids].all()
 return score[qidx]+2*resid[ids].mean(1)>0
yp=y[te];tm=t[te]; b=twin[te]>prior[te]
market_y=cl.reindex(tm-60).to_numpy()>cl.reindex(tm-86460).to_numpy()
assert (market_y==yp).all() and int(te.sum())==731
PRED={"TWIN":b,**{f"{k}_{label}":predict(x,frozen) for k,x in X.items() for label,frozen in [("online",False),("frozen",True)]}}
_,ix=np.unique(tm//604800,return_inverse=True)
rng=np.random.default_rng(183949)
draw=rng.integers(0,max(ix)+1,size=(1000,max(ix)+1))
def ba(p,q):
 return float((p[q].mean()+(~p[~q]).mean())/2)
def compare(p,b):
 change=p!=b; good=p==yp; delta=good.astype(int)-(b==yp)
 num=np.stack([np.bincount(ix,weights=delta*(yp==k),minlength=max(ix)+1) for k in (0,1)])
 den=np.stack([np.bincount(ix,weights=yp==k,minlength=max(ix)+1) for k in (0,1)])
 ci=np.quantile((num[:,draw].sum(-1)/den[:,draw].sum(-1)).mean(0),[.025,.975])
 return dict(lift=ba(p,yp)-ba(b,yp),ci=ci.tolist(),repairs=int((change&good).sum()),harms=int((change&~good).sum()))
out={k:dict(ba=ba(p,yp),by_year={yr:ba(p[(tm>=at(yr))&(tm<at(yr+1))],yp[(tm>=at(yr))&(tm<at(yr+1))]) for yr in (2020,2021)},vs_twin=compare(p,b),vs_frozen_ordered=compare(p,PRED["ordered_frozen"])) for k,p in PRED.items()}
print(json.dumps(dict(train=int(tr.sum()),monitor=int(te.sum()),dropped=omitted,rows=out),indent=2))
