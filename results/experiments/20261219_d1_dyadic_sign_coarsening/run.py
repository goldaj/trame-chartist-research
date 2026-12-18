"""Frozen J+1 dyadic sign coarsening; 2019 development only."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler

root, bank=map(Path,sys.argv[1:3])
def sha(p):
 with open(p,"rb") as f: return hashlib.file_digest(f,"sha256").hexdigest()

at=lambda yr:int(np.datetime64(f"{yr}-01-01","s").astype(int))
parts=[]; files={}
for yr in range(2017,2020):
 p=root/"input"/f"BTCUSD_bitstamp_1min_{yr}.csv.gz"
 files[p.name]=sha(p)
 a=pd.read_csv(p,usecols=["datetime_utc","close"])
 ts=pd.to_datetime(a.pop("datetime_utc"),utc=True).astype("int64").to_numpy()//10**9
 assert (np.diff(ts)>0).all() and at(yr)<=ts[0]<=ts[-1]<at(yr+1)
 parts.append(a.close.set_axis(ts))
cl=pd.concat(parts)
assert cl.index.is_unique
with np.load(bank,allow_pickle=False) as z:
 t=z["t"]
 assert t.max()<at(2022)
 hp=hashlib.sha256()
 for k in z.files: hp.update(k.encode()); hp.update(z[k].tobytes())
 bank_hash=hp.hexdigest(); assert bank_hash=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
 y,cut,prior=(z[k] for k in ("y","additive","prior"))
pre=t<at(2020)
t,y,cut,prior=(x[pre] for x in (t,y,cut,prior))
assert (t%86400==0).all() and t.max()<at(2020)
grid=(t-86460)[:,None]+np.arange(-86400,1,3600)
C=cl.reindex(grid.ravel()).to_numpy().reshape(-1,25)
valid=np.isfinite(C).all(1)&(C>0).all(1)
t,y,cut,prior,C=(a[valid] for a in (t,y,cut,prior,C))
tr=t<at(2019); te=~tr
target=cl.reindex(t[te]-60).to_numpy()
assert np.isfinite(target).all() and np.array_equal(target>C[te,-1],y[te])
r=np.diff(np.log(C),axis=1)
net=r.sum(1);total=np.abs(r).sum(1);den=np.maximum(total,1e-12)
def paths(r):
 return np.c_[np.zeros(len(r)),np.cumsum(r,axis=1)]
path=paths(r)
static=np.c_[net,total,np.ptp(path,axis=1)/den,np.abs(path).mean(1)/den]
def coarsen(increments):
 cols=[]
 gross=np.maximum(np.abs(increments).sum(1),1e-12)
 for w in (2,4,8):
  b=increments.reshape(-1,24//w,w).sum(2)
  pairs=np.sign(b[:,:-1])*np.sign(b[:,1:])
  cols.extend([(pairs>0).mean(1),(pairs<0).mean(1),np.abs(b).sum(1)/gross])
 return np.column_stack(cols)
assert np.allclose(coarsen(np.ones((1,24))),[[1,0,1]*3])
assert np.allclose(coarsen(np.tile([1,-1],12).reshape(1,-1)),np.zeros((1,9)))
gram=coarsen(r)
perm=np.argsort(np.random.default_rng(39207).random(r.shape),axis=1)
permuted=np.take_along_axis(r,perm,axis=1)
assert np.allclose(permuted.sum(1),r.sum(1))
control=coarsen(permuted)
assert int(te.sum())<=365 and int(tr.sum())<=730 and int(te.sum())>=350
def logit(x):
 p=np.clip(x,1e-6,1-1e-6); return np.log(p/(1-p))
offset=logit(cut)-logit(prior)
def fit(X):
 x=StandardScaler().fit(X[tr]).transform(X)
 x=np.c_[np.ones(len(x)),x]
 U=x[tr];Y=y[tr];o=offset[tr]
 def eval(w):
  l=o+U@w
  return (np.mean(np.logaddexp(0,l)-Y*l)+.0015*(w[1:]@w[1:]), U.T@(expit(l)-Y)/len(Y)+.003*np.r_[0,w[1:]])
 opt=minimize(eval,np.zeros(x.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12})
 assert opt.success, opt.message
 return offset[te]+x[te]@opt.x>0
Y=y[te];tm=t[te];base=cut[te]>prior[te]
def ba(p,q):
 return 50*(np.mean(p[q])+np.mean(~p[~q]))
def assess(p):
 return dict(ba=ba(p,Y),
  flips=int((p!=base).sum()),repairs=int(((p==Y)&(base!=Y)).sum()),harms=int(((p!=Y)&(base==Y)).sum()))
def paired_lower(p,base):
 weeks=(tm-tm[0])//604800
 n=int(weeks.max())+1
 cells=np.array([np.bincount(weeks,weights=w,minlength=n) for w in
   [Y,~Y,(p.astype(int)-base)*Y,(base.astype(int)-p)*(~Y)]])
 sample=np.random.default_rng(39208).integers(0,n,(2000,n))
 yp,yn,dp,dn=cells[:,sample].sum(axis=2)
 return float(np.quantile(50*(dp/yp+dn/yn),.05))
pred={"TWIN":base,"static":fit(static),"coarsened":fit(np.c_[static,gram]),"permutation":fit(np.c_[static,control])}
out={k:{**assess(p),"paired_lower95_pp":paired_lower(p,base)} for k,p in pred.items()}
print(json.dumps(dict(train=int(tr.sum()),dev_2019=int(te.sum()),dev_labels_match=True,bank_sha256=bank_hash,input_sha256=files,results=out, lower_coarsened_vs_static=paired_lower(pred['coarsened'],pred['static']),lower_coarsened_vs_permutation=paired_lower(pred['coarsened'],pred['permutation'])),indent=2))
