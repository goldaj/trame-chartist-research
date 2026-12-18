"""BTC J+1 synthetic seasonal null clocks. See PROTOCOL.md."""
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
tr=t<at(2020); te=~tr
periods=np.exp(np.random.default_rng(183967).uniform(np.log(2.4),np.log(90),32))
clock=(t-86400-at(2000))/86400
wd=(t//86400-1+3)%7
static=(wd[:,None]==np.arange(6)).astype(float)
X={"weekday":static}
for i,p in enumerate(periods):
 a=2*np.pi*clock/p
 X[f"clock_{i:02}"]=np.c_[static,np.sin(a),np.cos(a)]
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
out={k:dict(ba=ba(p,yp),by_year={yr:ba(p[(tm>=at(yr))&(tm<at(yr+1))],yp[(tm>=at(yr))&(tm<at(yr+1))]) for yr in (2020,2021)},vs_twin=compare(p,b),vs_static=compare(p,PRED["weekday"])) for k,p in PRED.items()}
print(json.dumps(dict(train=int(tr.sum()),monitor=int(te.sum()),periods=periods.tolist(),rows=out),indent=2))
