"""Frozen TWIN calendar calibration with a matched shifted-week witness."""
from pathlib import Path
import numpy as np
import sys,json,hashlib
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler
with np.load(Path(sys.argv[1]),allow_pickle=False) as z:
 hh=hashlib.sha256()
 for k in z.files:hh.update(k.encode());hh.update(z[k].tobytes())
 assert hh.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
 ticks=z["t"];assert ticks.max()<int(np.datetime64("2022-01-01","s").astype(int))
 take=ticks<int(np.datetime64("2020-01-01","s").astype(int))
 t=ticks[take];y=z["y"][take];prior=z["prior"][take];twin=z["additive"][take]
assert (t%86400==0).all() and (np.diff(t)>0).all()
def logit(q):
 q=np.clip(q,1e-6,1-1e-6);return np.log(q/(1-q))
w=((t-86400)//86400+3)%7
real=w>=5;control=w<=1;off=logit(twin)-logit(prior)
start=int(np.datetime64("2019-01-01","s").astype(int));train=t<start;dev=~train
assert int(train.sum())==730 and int(dev.sum())==365
def fit(F):
 U=StandardScaler().fit(F[train]).transform(F)
 U=np.c_[np.ones(len(U)),U]; X=U[train];v=y[train];f=off[train]
 def score(b):
  l=f+X@b;pen=.005*b[1:]@b[1:]
  return (float(np.mean(np.logaddexp(0,l)-v*l)+pen),X.T@(expit(l)-v)/len(v)+.01*np.r_[0,b[1:]])
 opt=minimize(score,np.zeros(X.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12});assert opt.success
 return (off[dev]+U[dev]@opt.x)>0
truth=y[dev];base=twin[dev]>prior[dev]; weekend=real[dev]; week=(t[dev]-t[dev][0])//604800; n=int(week.max())+1
idx=np.random.default_rng(8116).integers(0,n,(2000,n))
def metric(p):
 def ba(mask):
  q=mask&truth;a=mask&~truth
  return 50*(float(np.mean(p[q]))+float(np.mean(~p[a])))
 d=p.astype(int)-base.astype(int)
 a=np.array([np.bincount(week,weights=w,minlength=n) for w in [truth,~truth,d*truth,-d*~truth]])
 up,dn,ru,rd=a[:,idx].sum(axis=2)
 assert (up>0).all() and (dn>0).all()
 return {"ba":ba(np.ones(len(p),bool)),"ba_weekend":ba(weekend),"ba_weekday":ba(~weekend),
  "repairs":int(((p==truth)&(base!=truth)).sum()),"harms":int(((p!=truth)&(base==truth)).sum()),
  "lower95_vs_TWIN_pp":float(np.quantile(50*(ru/up+rd/dn),.05))}
res={k:metric(p) for k,p in {"TWIN":base,"global":fit(off[:,None]),"weekend":fit(np.c_[off,real,real*off]),"shift_plus2":fit(np.c_[off,control,control*off])}.items()}
print(json.dumps({"train":int(train.sum()),"dev":int(dev.sum()),"dev_weekend":int(weekend.sum()),"dev_weekday":int((~weekend).sum()),"bank_sha256":hh.hexdigest(),"rows":res},indent=2))
