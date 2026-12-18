"""Frozen D1 BTC quantile transport test; all inputs before 2022."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler

root, bank=map(Path,sys.argv[1:3])
with np.load(bank,allow_pickle=False) as a:
 h=hashlib.sha256()
 for k in a.files:
  h.update(k.encode());h.update(a[k].tobytes())
 assert h.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
 t,y,cut,prior=(a[k] for k in ("t","y","additive","prior"))
at=lambda yr:int(np.datetime64(f"{yr}-01-01","s").astype(int))
assert t.max()<at(2022) and (t%86400==0).all()
def sha(p):
 with open(p,"rb") as f: return hashlib.file_digest(f,"sha256").hexdigest()
close_parts=[]; bar_parts=[]; files={}
for yr in range(2017,2022):
 p=root/"input"/f"BTCUSD_bitstamp_1min_{yr}.csv.gz"
 files[p.name]=sha(p)
 a=pd.read_csv(p,usecols=["datetime_utc","high","low","close"])
 ts=pd.to_datetime(a.pop("datetime_utc"),utc=True).astype("int64").to_numpy()//10**9
 assert (np.diff(ts)>0).all() and at(yr)<=ts[0]<=ts[-1]<at(yr+1) and (ts%60==0).all()
 close_parts.append(a.close.set_axis(ts))
 group=a.groupby(ts//3600,sort=True)
 hr=group.agg({"high":"max","low":"min","close":"last"})
 hr=hr.where(group.size()==60)
 bar_parts.append(hr.set_axis(hr.index.to_numpy()*3600))
cl=pd.concat(close_parts);hr=pd.concat(bar_parts)
assert cl.index.is_unique and hr.index.is_unique
origin=t-86400
def hours(ago):
 end=origin-ago*86400
 ticks=end[:,None]-86460+3600*np.arange(25)
 assert np.all(ticks[:,-1]==end-60) and np.all(ticks[:,-1]<origin)
 return cl.reindex(ticks.ravel()).to_numpy().reshape(-1,25)
C=hours(0);P=hours(1);O=hours(8)
keep=np.ones(len(t),dtype=bool)
for a in (C,P,O):keep&=np.isfinite(a).all(1)&(a>0).all(1)
t,y,cut,prior,C,P,O,origin=(x[keep] for x in (t,y,cut,prior,C,P,O,origin))
tr=t<at(2020);te=~tr
target=cl.reindex(t[te]-60).to_numpy(); start=cl.reindex(origin[te]-60).to_numpy()
assert np.isfinite(target).all() and np.isfinite(start).all()
assert np.array_equal(start,C[te,-1]) and np.array_equal(target>start,y[te])
r,p,z=(np.diff(np.log(a),axis=1) for a in (C,P,O))
def quant(a):
 a=a/np.maximum(np.abs(a).mean(1,keepdims=True),1e-12)
 return np.quantile(a,[.1,.25,.5,.75,.9],axis=1,method="linear").T
Q,U,Z=(quant(a) for a in (r,p,z))
static=np.c_[r.sum(1),np.abs(r).sum(1),Q]
def transport(x,y):
 d=x-y
 return np.c_[d,np.abs(d).mean(1),d[:,4]+d[:,0]-2*d[:,2]]
a=np.array([[0,1,2,3,4]])
assert np.array_equal(transport(a,a),np.zeros((1,7)))
assert np.array_equal(transport(a+2,a),[[2,2,2,2,2,2,0]])
ordered=transport(Q,U);control=transport(Q,Z)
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
def lower(p):
 weeks=(tm-tm[0])//(14*86400);n=int(weeks.max())+1
 cells=np.array([np.bincount(weeks,weights=w,minlength=n) for w in
   [Y,~Y,(p.astype(int)-base)*Y,(base.astype(int)-p)*(~Y)]])
 sample=np.random.default_rng(34231).integers(0,n,(2000,n))
 yp,yn,dp,dn=cells[:,sample].sum(axis=2)
 return float(np.quantile(50*(dp/yp+dn/yn),.05))
def assess(p):
 return dict(ba=ba(p,Y),paired_lower95_pp=lower(p),by_year={yr:ba(p[(tm>=at(yr))&(tm<at(yr+1))],Y[(tm>=at(yr))&(tm<at(yr+1))]) for yr in (2020,2021)},
  flips=int((p!=base).sum()),repairs=int(((p==Y)&(base!=Y)).sum()),harms=int(((p!=Y)&(base==Y)).sum()))
out={k:assess(p) for k,p in {"TWIN":base,"static":fit(static),"transport":fit(np.c_[static,ordered]),"week_delayed":fit(np.c_[static,control])}.items()}
print(json.dumps(dict(train=int(tr.sum()),monitor=int(te.sum()),monitor_labels_match=True,bank_logical_sha256="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0",input_sha256=files,results=out),indent=2))

