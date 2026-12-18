"""Causal reference-miss classifier for pre-specified complementary experts."""
import json, sys, hashlib
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler

def load(path,hours,base,names):
 p=Path(path)
 with np.load(p,allow_pickle=False) as z:
  hs=hashlib.sha256()
  if hours==1: hs.update(p.read_bytes())
  else:
   for k in z.files: hs.update(k.encode()); hs.update(z[k].tobytes())
  assert hs.hexdigest()==(
   "a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01" if hours==1
   else "9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0")
  t=z["t"]; assert t.max()<int(np.datetime64("2022-01-01","s").astype(int))
  d=int(np.datetime64("2020-01-01","s").astype(int))
  keep=t<d; t=t[keep]; pp=z["prior"][keep]
  q=np.column_stack([z[k][keep] for k in (base,*names)])
  assert np.isfinite(q).all() and np.isfinite(pp).all()
  y=z["y"][keep]; assert y.dtype==bool
 assert np.all(np.diff(t)>0) and np.all(t%(hours*3600)==0)
 def logit(q):
  q=np.clip(q,1e-6,1-1e-6)
  return np.log(q/(1-q))
 return t,y,logit(q)-logit(pp[:,None]),hs.hexdigest()

def assess(t,y,base,p):
 def ba(p):
  return 50*(np.mean(p[y])+np.mean(~p[~y]))
 weeks=(t-t[0])//604800; k=int(weeks.max())+1
 v=p.astype(int)-base.astype(int)
 cells=np.array([np.bincount(weeks,weights=w,minlength=k) for w in [y,~y,v*y,-v*~y]])
 sample=np.random.default_rng(19321).integers(0,k,(2000,k))
 yp,yn,dp,dn=cells[:,sample].sum(axis=2)
 assert (yp>0).all() and (yn>0).all()
 return {"ba":ba(p),"repairs":int(((p==y)&(base!=y)).sum()),
  "harms":int(((p!=y)&(base==y)).sum()),"overrides":int((p!=base).sum()),
  "lower95_pp":float(np.quantile(50*(dp/yp+dn/yn),.05))}

def run(path,hour,b,names):
 t,y,q,h=load(path,hour,b,names)
 prior=q[:,0]>0
 expert=q[:,1:]>0
 disag=(expert!=prior[:,None]).astype(float); n=disag.sum(1)
 available=n>0
 confidence=np.abs(q[:,0]); signs=np.c_[confidence,disag]
 X=np.c_[signs,np.abs(q[:,1:]),n*confidence]
 first=int(np.datetime64("2019-01-01","s").astype(int))
 dev=t>=first; train=~dev & available
 assert int(dev.sum())==(8760 if hour==1 else 365)
 Y=(prior!=y).astype(float)
 def fit(X):
  sc=StandardScaler().fit(X[train]);allx=sc.transform(X)
  allx=np.c_[np.ones(len(allx)),allx]; U=allx[train];v=Y[train]
  assert len(v)>20 and 0<v.mean()<1
  def f(w):
   q=U@w
   return float(np.mean(np.logaddexp(0,q)-v*q)+.005*(w[1:]@w[1:])),U.T@(expit(q)-v)/len(v)+.01*np.r_[0,w[1:]]
  ans=minimize(f,np.zeros(U.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12});assert ans.success
  p=expit(allx@ans.x)
  return prior^(available&(p>.60))
 variants={"reference":prior,"confidence":fit(confidence[:,None]),"categorical":fit(signs),"full":fit(X)}
 return {"train_all":int((~dev).sum()),"train_eligible":int(train.sum()),"dev":int(dev.sum()),"dev_eligible":int((available&dev).sum()),
  "dev_eligible_baseline_misses":int((available&dev&(prior!=y)).sum()),"bank_sha256":h,
  "results":{k:assess(t[dev],y[dev],prior[dev],p[dev]) for k,p in variants.items()}}
print(json.dumps({"H+1":run(sys.argv[1],1,"cut",("only_h1","min15")),"J+1":run(sys.argv[2],24,"additive",("daily","compass"))},indent=2))
