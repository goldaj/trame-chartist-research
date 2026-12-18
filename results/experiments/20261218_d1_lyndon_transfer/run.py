"""BTC J+1 closed-day Lyndon grammar; see frozen PROTOCOL.md."""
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
r=np.diff(np.log(P),axis=1)
word=(np.sign(r)+1).astype(np.int8)
ret=np.clip(np.log(P[:,-1]/P[:,0]),-.25,.25)
base_x=np.c_[ret,np.abs(ret),(word==0).mean(1),(word==1).mean(1)]
def duval(a):
 n=len(a)
 i=0
 L=[]
 while i<n:
  j,k=i+1,i
  while j<n and a[k]<=a[j]:
   k=i if a[k]<a[j] else k+1
   j+=1
  d=j-k
  while i<=k:
   L.append(d);i+=d
 return L
assert duval([0,1,0,1])==[2,2] and duval([2,2,2])==[1,1,1] and duval([0,1,2])==[3]
def feats(z):
 def row(a):
  L=duval(a.tolist())
  assert sum(L)==len(a)
  return [len(L),max(L),L[0],L[-1],L.count(1)/len(L),sum(d*d for d in L)/len(L)]
 return np.c_[base_x,np.array([row(a) for a in z])]
rng=np.random.default_rng(363181)
perm=np.argsort(rng.random(word.shape),axis=1)
X={"static":base_x,"lyndon":feats(word),
          "reversed":feats(word[:,::-1]),"permuted":feats(np.take_along_axis(word,perm,axis=1))}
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
assert (market_y==yp).all()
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
 return dict(lift=ba(p,yp)-ba(b,yp),ci=ci.tolist(),changes=int(change.sum()),repairs=int((change&good).sum()),harms=int((change&~good).sum()))
out={k:dict(ba=ba(p,yp),by_year={yr:ba(p[(tm>=at(yr))&(tm<at(yr+1))],yp[(tm>=at(yr))&(tm<at(yr+1))]) for yr in (2020,2021)},vs_twin=compare(p,b),vs_static=compare(p,PRED["static"])) for k,p in PRED.items()}
print(json.dumps(dict(train=int(tr.sum()),monitor=int(te.sum()),dropped=omitted,rows=out),indent=2))
