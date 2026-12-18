"""Frozen ordered excursion grammar H1; development only."""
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
with np.load(bank,allow_pickle=False) as z:
 t=z["t"]
 assert t.max()<at(2022)
 y,cut,prior=(z[k] for k in ("y","cut","prior"))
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
def excursions(A,D):
 i,j=np.triu_indices(A.shape[1],0)
 out=np.zeros((len(A),8))
 for lo in range(0,len(A),1024):
  a=A[lo:lo+1024]; d=D[lo:lo+1024]; row=np.arange(len(a))
  change=a[:,j]-a[:,i]
  for k,sign in enumerate([1,-1]):
   ix=np.argmax(sign*change,axis=1)
   peak=sign*a[row,j[ix]]
   future=np.where(np.arange(a.shape[1])[None,:]>=j[ix,None],sign*a,np.inf)
   rec=np.where(sign*change[row,ix]>0,np.maximum(0,peak-np.min(future,axis=1))/d,0.)
   out[lo:lo+len(a),4*k:4*k+4]=np.c_[sign*change[row,ix]/d,i[ix]/(a.shape[1]-1),j[ix]/(a.shape[1]-1),rec]
 return out
assert np.allclose(excursions(np.array([[0,2,1,-1,0.]]),np.array([6.])),
 [[2/6,0,1/4,3/6,3/6,1/4,3/4,1/6]])
flat=excursions(np.zeros((1,5)),np.ones(1))
assert (flat[:,[0,3,4,7]]==0).all()
reverse_path=paths(r[:,::-1])
assert np.allclose(reverse_path[:,-1],path[:,-1]) and np.allclose(np.ptp(reverse_path,axis=1),np.ptp(path,axis=1))
gram=excursions(path,den)
control=excursions(reverse_path,den)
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
def paired_lower(p,base):
 weeks=(tm-tm[0])//604800
 n=int(weeks.max())+1
 cells=np.array([np.bincount(weeks,weights=w,minlength=n) for w in
   [Y,~Y,(p.astype(int)-base)*Y,(base.astype(int)-p)*(~Y)]])
 sample=np.random.default_rng(34102).integers(0,n,(2000,n))
 yp,yn,dp,dn=cells[:,sample].sum(axis=2)
 return float(np.quantile(50*(dp/yp+dn/yn),.05))
pred={"CUT":base,"static":fit(static),"excursion":fit(np.c_[static,gram]),"reverse":fit(np.c_[static,control])}
out={k:{**assess(p),"paired_lower95_pp":paired_lower(p,base)} for k,p in pred.items()}
print(json.dumps(dict(train=int(tr.sum()),dev_2019=int(te.sum()),dev_labels_match=True,bank_sha256=bank_hash,input_sha256=files,results=out, lower_excursion_vs_static=paired_lower(pred['excursion'],pred['static']),lower_excursion_vs_reverse=paired_lower(pred['excursion'],pred['reverse'])),indent=2))
