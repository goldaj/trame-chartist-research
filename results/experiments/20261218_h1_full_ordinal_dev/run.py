"""Frozen development-only H1 block ranks (2017–19)."""
import hashlib, itertools, json, sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import expit
from scipy.stats import rankdata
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
r=r.reshape(-1,5,6)
den=np.maximum(np.abs(r).sum((1,2)),1e-12)
def blocks(r, den):
 return np.stack((r.sum(2),np.abs(r).sum(2),r[:,:,:3].sum(2)-r[:,:,3:].sum(2)),axis=2)/den[:,None,None]
def syntax(a):
 return np.c_[np.sign(np.diff(a[:,:,0],axis=1)),np.sign(np.diff(a[:,:,1],axis=1)),np.sign(a[:,:,2])]
a=blocks(r,den)
def bag(a,canonical):
 ids=(np.lexsort((a[:,:,2],a[:,:,1],a[:,:,0]),axis=1) if canonical
      else np.argsort(a[:,:,0],axis=1,kind="stable"))
 return np.take_along_axis(a,ids[:,:,None],axis=1)
fixed=bag(a,True)
assert np.array_equal(bag(a[:,[2,0,4,1,3]],True),fixed)
static=np.c_[fixed.reshape(-1,15),r.sum((1,2)),den]
order=syntax(a)
def ranks(a):
 return np.c_[rankdata(a[:,:,0],axis=1)-3,rankdata(a[:,:,1],axis=1)-3]
rp=ranks(a)
perm=np.argsort(np.random.default_rng(28731).random(a.shape[:2]),axis=1)
control=ranks(np.take_along_axis(a,perm[:,:,None],axis=1))
p=np.array(list(itertools.permutations(range(1,6))))
assert len(np.unique(ranks(np.repeat(p[:,:,None],3,axis=2)),axis=0))==120
ties=ranks(np.array([[[1,1,0],[1,1,0],[2,2,0],[3,3,0],[4,4,0]]]))
assert np.array_equal(ties[0,:2],[-1.5,-1.5])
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
 sample=np.random.default_rng(28732).integers(0,n,(2000,n))
 yp,yn,dp,dn=cells[:,sample].sum(axis=2)
 return float(np.quantile(50*(dp/yp+dn/yn),.05))
pred={"CUT":base,"static":fit(static),"signs":fit(np.c_[static,order]),"ranks":fit(np.c_[static,rp]),"permuted_ranks":fit(np.c_[static,control])}
out={k:{**assess(p),"paired_lower95_pp":paired_lower(p)} for k,p in pred.items()}
print(json.dumps(dict(train=int(tr.sum()),dev_2019=int(te.sum()),dev_labels_match=True,bank_sha256=bank_hash,input_sha256=files,results=out),indent=2))
