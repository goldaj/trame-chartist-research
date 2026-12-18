"""Frozen lower-star path persistence H1 (2017–19 development only)."""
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
bank_hash=sha(bank)
assert bank_hash=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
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
with np.load(bank,allow_pickle=False) as z:t,y,cut,prior=(z[k] for k in ("t","y","cut","prior"))
pre=t<at(2020)
t,y,cut,prior=(x[pre] for x in (t,y,cut,prior))
assert (t%3600==0).all() and t.max()<at(2020)
grid=(t-3660)[:,None]+np.arange(-3600,1,120)
C=cl.reindex(grid.ravel()).to_numpy().reshape(-1,31)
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
def barcode(a):
 a=list(a)
 order=sorted(range(len(a)),key=lambda i:(a[i],i))
 parent=[-1]*len(a);out=[]
 def root(i):
  while parent[i]!=i:
   parent[i]=parent[parent[i]];i=parent[i]
  return i
 for i in order:
  parent[i]=i
  for j in (i-1,i+1):
   if j<0 or j>=len(a) or parent[j]<0:continue
   u=root(i);v=root(j)
   if u==v:continue
   older,dies=sorted((u,v),key=lambda p:(a[p],p))
   p=a[i]-a[dies]
   if p>0:out.append(p)
   parent[dies]=older
 return out
assert barcode([0,1,2,3])==[]
assert barcode([0,2,1,3])==[1]
assert barcode([3,1,2,0])==[1]
assert sorted(barcode([0,2,0,3,-1,2]))==sorted(barcode([2,-1,3,0,2,0]))
def fields(x,scale):
 b=[v/scale for v in barcode(x)]
 return [max(b,default=0),sum(b),sum(v>.1 for v in b)/30]
def persistence(path):
 x=np.asarray([fields(a,d) for a,d in zip(path,den)])
 y=np.asarray([fields(-a,d) for a,d in zip(path,den)])
 return np.c_[x,y]
gram=persistence(path)
assert fields(-np.array([0,2,1,3]),1)==[1,1,1/30]
perm=np.argsort(np.random.default_rng(28761).random(r.shape),axis=1)
control=persistence(paths(np.take_along_axis(r,perm,axis=1)))
assert len(t)==26277 and int(te.sum())==8760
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
def paired_lower(p):
 weeks=(tm-tm[0])//604800
 n=int(weeks.max())+1
 cells=np.array([np.bincount(weeks,weights=w,minlength=n) for w in
   [Y,~Y,(p.astype(int)-base)*Y,(base.astype(int)-p)*(~Y)]])
 sample=np.random.default_rng(28762).integers(0,n,(2000,n))
 yp,yn,dp,dn=cells[:,sample].sum(axis=2)
 return float(np.quantile(50*(dp/yp+dn/yn),.05))
pred={"CUT":base,"static":fit(static),"persistence":fit(np.c_[static,gram]),"permuted_persistence":fit(np.c_[static,control])}
out={k:{**assess(p),"paired_lower95_pp":paired_lower(p)} for k,p in pred.items()}
print(json.dumps(dict(train=int(tr.sum()),dev_2019=int(te.sum()),dev_labels_match=True,bank_sha256=bank_hash,input_sha256=files,results=out),indent=2))
