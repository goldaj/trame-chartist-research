"""Pre-registered BTC intrahour detrended-bridge grammar, entirely pre-2022."""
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
for yr in range(2017,2022):
 p=root/"input"/f"BTCUSD_bitstamp_1min_{yr}.csv.gz"
 files[p.name]=sha(p)
 a=pd.read_csv(p,usecols=["datetime_utc","close"])
 ts=pd.to_datetime(a.pop("datetime_utc"),utc=True).astype("int64").to_numpy()//10**9
 assert (np.diff(ts)>0).all() and at(yr)<=ts[0]<=ts[-1]<at(yr+1)
 parts.append(a.close.set_axis(ts))
cl=pd.concat(parts)
assert cl.index.is_unique
with np.load(bank,allow_pickle=False) as z:t,y,cut,prior=(z[k] for k in ("t","y","cut","prior"))
assert (t%3600==0).all() and t.max()<at(2022)
grid=(t-3660)[:,None]+np.arange(-3600,1,120)
C=cl.reindex(grid.ravel()).to_numpy().reshape(-1,31)
valid=np.isfinite(C).all(1)&(C>0).all(1)
t,y,cut,prior,C=(a[valid] for a in (t,y,cut,prior,C))
tr=t<at(2020); te=~tr
target=cl.reindex(t[te]-60).to_numpy()
assert np.isfinite(target).all() and np.array_equal(target>C[te,-1],y[te])
r=np.diff(np.log(C),axis=1)
def bridge(r):
 path=np.cumsum(r,axis=1)[:,:-1]
 net=r.sum(axis=1)
 total=np.abs(r).sum(axis=1)
 b=(path-net[:,None]*np.arange(1,30)/30)/np.maximum(total[:,None],1e-12)
 b[np.abs(b)<1e-12]=0
 return b,net,total
def ordered(b):
 s=np.sign(b).astype("int8")
 cur=np.zeros(len(b),int);last=np.zeros(len(b),int)
 pos=np.zeros(len(b),int);neg=np.zeros(len(b),int)
 bestp=pos.copy();bestn=neg.copy()
 for x in s.T:
  cur+=(x!=0)&(last!=0)&(x!=last)
  last=np.where(x!=0,x,last)
  pos=np.where(x>0,pos+1,0); neg=np.where(x<0,neg+1,0)
  bestp=np.maximum(bestp,pos);bestn=np.maximum(bestn,neg)
 return np.c_[cur,bestp,bestn,np.argmax(np.abs(b),axis=1),b[:,15:].sum(axis=1)-b[:,:14].sum(axis=1)]
b,net,total=bridge(r)
assert np.allclose(bridge(np.ones((1,30)))[0],0) and np.allclose(bridge(-r[:2])[0],-b[:2])
static=np.c_[net,total,(b>0).mean(axis=1),np.abs(b).mean(axis=1)]
order=ordered(b)
perm=np.argsort(np.random.default_rng(28711).random(r.shape),axis=1)
control=ordered(bridge(np.take_along_axis(r,perm,axis=1))[0])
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
 return dict(ba=ba(p,Y),by_year={yr:ba(p[(tm>=at(yr))&(tm<at(yr+1))],Y[(tm>=at(yr))&(tm<at(yr+1))]) for yr in (2020,2021)},
  flips=int((p!=base).sum()),repairs=int(((p==Y)&(base!=Y)).sum()),harms=int(((p!=Y)&(base==Y)).sum()))
out={k:assess(p) for k,p in {"CUT":base,"static":fit(static),"ordered":fit(np.c_[static,order]),"permuted":fit(np.c_[static,control])}.items()}
print(json.dumps(dict(train=int(tr.sum()),monitor=int(te.sum()),monitor_labels_match=True,bank_sha256=bank_hash,input_sha256=files,results=out),indent=2))
