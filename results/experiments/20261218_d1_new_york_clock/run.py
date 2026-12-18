"""Frozen nominal New York versus UTC window on D1 BTC, all before 2022."""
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
close_parts=[]; files={}
for yr in range(2017,2022):
 p=root/"input"/f"BTCUSD_bitstamp_1min_{yr}.csv.gz"
 files[p.name]=sha(p)
 a=pd.read_csv(p,usecols=["datetime_utc","close"])
 ts=pd.to_datetime(a.pop("datetime_utc"),utc=True).astype("int64").to_numpy()//10**9
 assert (np.diff(ts)>0).all() and at(yr)<=ts[0]<=ts[-1]<at(yr+1) and (ts%60==0).all()
 close_parts.append(a.close.set_axis(ts))
cl=pd.concat(close_parts)
assert cl.index.is_unique
origin=t-86400
grid=(origin-86400)[:,None]+60*np.arange(1440)
anchor=cl.reindex(origin-86460).to_numpy()
V=cl.reindex(grid.ravel()).to_numpy().reshape(-1,1440)
valid=np.isfinite(V).all(1)&(V>0).all(1)&np.isfinite(anchor)&(anchor>0)
original=dict(train=int((t<at(2020)).sum()),monitor=int((t>=at(2020)).sum()))
t,y,cut,prior,V,anchor,origin=(x[valid] for x in (t,y,cut,prior,V,anchor,origin))
tr=t<at(2020);te=~tr
target=cl.reindex(t[te]-60).to_numpy()
start=cl.reindex(origin[te]-60).to_numpy()
assert np.isfinite(target).all() and np.array_equal(start,V[te,-1])
assert np.array_equal(target>start,y[te])
r=np.diff(np.c_[np.zeros(len(V)),np.log(V/anchor[:,None])],axis=1)
assert (int(tr.sum()),int(te.sum()))==(1092,731), (original,int(tr.sum()),int(te.sum()))
tot=np.abs(r).sum(1)
den=np.maximum(tot,1e-12)
utc=pd.to_datetime(origin-86400+43200,unit="s",utc=True)
d=utc.dayofweek.to_numpy()
def local_index(utc,minute):
 base=utc.tz_convert("America/New_York").tz_localize(None).normalize()
 time=(base+pd.to_timedelta(minute,unit="m")).tz_localize("America/New_York").tz_convert("UTC")
 return ((time.asi8//10**9-utc.normalize().asi8//10**9)//60)
fixture=pd.DatetimeIndex(["2020-03-08T12:00Z","2021-11-07T12:00Z"])
assert np.array_equal(local_index(fixture,570),[810,870])
def window(i):
 k=(np.zeros(len(r),int)+i)[:,None]+np.arange(390)[None,:]
 assert k.min()>=0 and k.max()<1440
 a=np.take_along_axis(r,k,axis=1)
 return np.c_[a.sum(1),np.abs(a).sum(1),a[:,:195].sum(1)-a[:,195:].sum(1)]/den[:,None]
static=np.c_[r.sum(1),tot,np.sin(2*np.pi*d/7),np.cos(2*np.pi*d/7)]
ney=window(local_index(utc,570))
fixed=window(840)
shift=window(local_index(utc,390))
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
def paired_lower(p):
 weeks=(tm-tm[0])//(14*86400)
 n=int(weeks.max())+1
 cells=np.array([np.bincount(weeks,weights=w,minlength=n) for w in
   [Y,~Y,(p.astype(int)-base)*Y,(base.astype(int)-p)*(~Y)]])
 sample=np.random.default_rng(28741).integers(0,n,(2000,n))
 yp,yn,dp,dn=cells[:,sample].sum(axis=2)
 return float(np.quantile(50*(dp/yp+dn/yn),.05))
pred={"TWIN":base,"static":fit(static),"ny_nominal":fit(np.c_[static,ney]),"utc_fixed":fit(np.c_[static,fixed]),"ny_shifted":fit(np.c_[static,shift])}
out={k:{**assess(p),"paired_lower95_pp":paired_lower(p)} for k,p in pred.items()}
print(json.dumps(dict(train=int(tr.sum()),monitor=int(te.sum()),monitor_labels_match=True,bank_logical_sha256="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0",input_sha256=files,results=out),indent=2))
