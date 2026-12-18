"""BTC J+1 matched rotations of training weights. See PROTOCOL.md."""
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
level=np.median(np.abs(R[tr][R[tr]!=0]))
kind=(np.abs(R)>=level)&(R!=0)
tok=np.sign(R).astype(int)*(1+kind)
static=np.column_stack([R.sum(axis=1),*[f for k in (-2,-1,1,2) for f in ((tok==k).sum(1), (np.abs(R)*(tok==k)).sum(1))]])
target_end=cl.reindex(t[tr]-60).to_numpy()
assert np.isfinite(target_end).all() and (target_end>0).all()
target_r=np.log(target_end/P[tr,-1])
assert ((target_r>0)==y[tr]).all()
m=np.median(np.abs(target_r[target_r!=0]))
w=np.clip(np.sqrt(np.abs(target_r)/m),.25,4.0)
weights={"uniform":np.ones(tr.sum()),"emphasize_margin":w,"emphasize_near_zero":1/w}
weights={k:v/v.mean() for k,v in weights.items()}
assert all(np.isfinite(v).all() and len(v)==tr.sum() for v in weights.values())
def logit(p):
 p=np.clip(p,1e-8,1-1e-8)
 return np.log(p/(1-p))
score=logit(twin)-logit(prior)
def predict(x,weight):
 z=StandardScaler().fit(x[tr]).transform(x)
 a=z[tr]
 def obj(b):
  u=score[tr]+a@b
  return float(np.mean(weight*(np.logaddexp(0,u)-y[tr]*u))+.05*np.dot(b,b)),a.T@(weight*(expit(u)-y[tr]))/len(u)+.1*b
 fit=minimize(obj,np.zeros(a.shape[1]),method="BFGS",jac=True)
 assert fit.success
 return score[te]+z[te]@fit.x>0
yp=y[te];tm=t[te]; b=twin[te]>prior[te]
PRED={"TWIN":b,**{k:predict(static,w) for k,w in weights.items()}}
def ba(p,q):
 return float((p[q].mean()+(~p[~q]).mean())/2)
rng=np.random.default_rng(183990)
train_t=t[tr];train_y=y[tr]
strata=[np.flatnonzero((train_t>=at(yr))&(train_t<at(yr+1))&(train_y==sign))
        for yr in (2017,2018,2019) for sign in (False,True)]
assert all(len(ix)>1 for ix in strata)
shifts=[[int(rng.integers(1,len(ix))) for ix in strata] for j in range(32)]
out={}
for name in ("emphasize_margin","emphasize_near_zero"):
 weight=weights[name]; actual=ba(PRED[name],yp); vals=[]
 for sh in shifts:
  w=weight.copy()
  for ix,d in zip(strata,sh):
   w[ix]=np.roll(w[ix],d)
   assert np.array_equal(np.sort(w[ix]),np.sort(weight[ix]))
  vals.append(ba(predict(static,w),yp))
 out[name]=dict(observed=actual,median=float(np.median(vals)),lo=float(min(vals)),hi=float(max(vals)),
  greater_or_equal=sum(v>=actual-1e-14 for v in vals),gte_TWIN=sum(v>=ba(b,yp)-1e-14 for v in vals),scores=vals)
print(json.dumps(dict(train=int(tr.sum()),monitor=int(te.sum()),twin=ba(b,yp),uniform=ba(PRED["uniform"],yp),
 shifts=shifts,rows=out),indent=2))
