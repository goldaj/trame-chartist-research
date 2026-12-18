"""Frozen H1 wick-volume protocol, cut-off before 2022."""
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
cols=["open","high","low","close","volume"]
for yr in range(2017,2022):
 p=root/"input"/f"BTCUSD_bitstamp_1min_{yr}.csv.gz"
 files[p.name]=sha(p)
 a=pd.read_csv(p,usecols=["datetime_utc"]+cols)
 ts=pd.to_datetime(a.pop("datetime_utc"),utc=True).astype("int64").to_numpy()//10**9
 assert (np.diff(ts)>0).all() and at(yr)<=ts[0]<=ts[-1]<at(yr+1) and (ts%60==0).all()
 parts.append(a[cols].set_axis(ts))
bars=pd.concat(parts)
assert bars.index.is_unique
with np.load(bank,allow_pickle=False) as z:
 t,y,cut,prior=(z[k] for k in ("t","y","cut","prior"))
assert t.max()<at(2022) and (t%3600==0).all()
grid=(t-3660)[:,None]+np.arange(-3540,1,60)
assert (grid.max(1)<t-3600).all() and (grid.min(1)==t-7200).all()
B=bars.reindex(grid.ravel()).to_numpy().reshape(-1,60,5)
anchor=bars.close.reindex(t-7260).to_numpy()
valid=np.isfinite(B).all((1,2))&(B[:,:,:4]>0).all((1,2))&(B[:,:,4]>=0).all(1)&np.isfinite(anchor)&(anchor>0)
t,y,cut,prior,B,anchor=(a[valid] for a in (t,y,cut,prior,B,anchor))
tr=t<at(2020); te=~tr
target=bars.close.reindex(t[te]-60).to_numpy()
assert np.isfinite(target).all() and np.array_equal(target>B[te,-1,3],y[te])
O,H,L,C,V=np.moveaxis(B,2,0)
U=np.maximum(np.log(H/np.maximum(O,C)),0)
D=np.maximum(np.log(np.minimum(O,C)/L),0)
def asym(u,d,axis=1):
 return (u-d).sum(axis)/np.maximum((u+d).sum(axis),1e-12)
static=np.c_[np.log(C[:,-1]/anchor),np.log(H/L).sum(1),np.log1p(V.sum(1)),asym(U,D)]
def fields(u,d,v):
 ans=[]
 for a in (slice(0,30),slice(30,None)):
  idx=np.argsort(-v[:,a],axis=1,kind="stable")[:,:15]
  ans.append(asym(np.take_along_axis(u[:,a],idx,axis=1),np.take_along_axis(d[:,a],idx,axis=1)))
 return np.column_stack(ans)
chk=np.ones((1,60)); zero=np.zeros_like(chk)
assert np.allclose(fields(chk,zero,zero),1) and np.allclose(fields(zero,zero,chk),0)
dose=fields(U,D,V)
control=fields(U,D,np.roll(V,11,axis=1))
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
 sample=np.random.default_rng(34243).integers(0,n,(2000,n))
 yp,yn,dp,dn=cells[:,sample].sum(axis=2)
 return float(np.quantile(50*(dp/yp+dn/yn),.05))
pred={"CUT":base,"static":fit(static),"tail_volume":fit(np.c_[static,dose]),"shifted":fit(np.c_[static,control])}
out={k:{**assess(p),"paired_lower95_pp":paired_lower(p),"by_year":{yr:ba(p[(tm>=at(yr))&(tm<at(yr+1))],Y[(tm>=at(yr))&(tm<at(yr+1))]) for yr in (2020,2021)}} for k,p in pred.items()}
print(json.dumps(dict(train=int(tr.sum()),monitor=int(te.sum()),monitor_labels_match=True,bank_sha256=bank_hash,input_sha256=files,results=out),indent=2))
