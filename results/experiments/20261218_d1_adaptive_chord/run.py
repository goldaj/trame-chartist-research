"""BTC J+1 adaptive closed-path segmentation; see frozen PROTOCOL.md."""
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
def adaptive(path, tol, depth=2):
 n=len(path)-1
 def cut(a,b,d):
  if not d or b-a<2:return [a,b]
  s=path[a:b+1]-np.linspace(path[a],path[b],b-a+1)
  j=1+int(np.argmax(np.abs(s[1:-1])))
  if abs(s[j])<=tol:return [a,b]
  return cut(a,a+j,d-1)[:-1]+cut(a+j,b,d-1)
 return np.array(cut(0,n,depth))
assert adaptive(np.arange(25),.01).tolist()==[0,24]
assert adaptive(np.array([0.,2.,0.]),.1).tolist()==[0,1,2]
assert np.array_equal(adaptive(np.array([0.,-2.,0.]),.1),[0,1,2])
def features(ret, fixed=False):
 result=[]
 for r in ret:
  path=np.r_[0,np.cumsum(r)]
  L=np.abs(r).sum()
  if not L:
   result.append([0]*5);continue
  t=np.array([0,6,12,18,24]) if fixed else adaptive(path,.075*L)
  dx=np.diff(path[t])/L; dt=np.diff(t)/24
  sign=np.sign(dx)
  result.append([len(dx)/4,dx[-1],float(dx[np.argmax(abs(dx))]),
      float(np.dot(dx,dt)),float(np.count_nonzero(sign[1:]*sign[:-1]<0))/3])
 return np.array(result)
perm=np.random.default_rng(855809).permutation(24)
X={"static":static,"adaptive":np.c_[static,features(R)],"fixed":np.c_[static,features(R,True)],
   "permuted":np.c_[static,features(R[:,perm])]}
def logit(p):
 p=np.clip(p,1e-8,1-1e-8)
 return np.log(p/(1-p))
score=logit(twin)-logit(prior)
def predict(x):
 z=StandardScaler().fit(x[tr]).transform(x)
 a=z[tr]
 def obj(b):
  u=score[tr]+a@b
  return float(np.mean(np.logaddexp(0,u)-y[tr]*u)+.05*np.dot(b,b)),a.T@(expit(u)-y[tr])/len(u)+.1*b
 fit=minimize(obj,np.zeros(a.shape[1]),method="BFGS",jac=True)
 assert fit.success
 return score[te]+z[te]@fit.x>0
yp=y[te];tm=t[te]; b=twin[te]>prior[te]
market_y=cl.reindex(tm-60).to_numpy()>cl.reindex(tm-86460).to_numpy()
assert (market_y==yp).all() and int(te.sum())==731
PRED={"TWIN":b,**{k:predict(x) for k,x in X.items()}}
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
out={k:dict(ba=ba(p,yp),by_year={yr:ba(p[(tm>=at(yr))&(tm<at(yr+1))],yp[(tm>=at(yr))&(tm<at(yr+1))]) for yr in (2020,2021)},vs_twin=compare(p,b),vs_static=compare(p,PRED["static"])) for k,p in PRED.items()}
print(json.dumps(dict(train=int(tr.sum()),monitor=int(te.sum()),dropped=omitted,magnitude_split=float(level),rows=out),indent=2))
