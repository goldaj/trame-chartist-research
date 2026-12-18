"""Frozen D1 BTC wick lead-lag test; all inputs before 2022."""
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
grid=(origin-86400)[:,None]+3600*np.arange(24)
assert (grid.max(1)+3600==origin).all()
V=hr.reindex(grid.ravel()).to_numpy().reshape(-1,24,3)
anchor=cl.reindex(origin-86460).to_numpy()
assert (origin-86460<grid.min(1)).all()
valid=np.isfinite(V).all((1,2))&(V>0).all((1,2))&np.isfinite(anchor)&(anchor>0)
t,y,cut,prior,V,anchor,origin=(x[valid] for x in (t,y,cut,prior,V,anchor,origin))
tr=t<at(2020);te=~tr
target=cl.reindex(t[te]-60).to_numpy(); start=cl.reindex(origin[te]-60).to_numpy()
assert np.isfinite(target).all() and np.isfinite(start).all()
assert np.array_equal(start,V[te,-1,2]) and np.array_equal(target>start,y[te])
b=np.log(V/anchor[:,None,None]); H,L,C=(b[:,:,j] for j in range(3))
assert (H>=C-1e-12).all() and (L<=C+1e-12).all()
tot=np.abs(np.diff(np.c_[np.zeros(len(C)),C],axis=1)).sum(1)
static=np.c_[C[:,-1],tot,(C>0).mean(1),np.abs(C).mean(1)]
X=np.log(V[:,:,0]/V[:,:,2]);Yw=np.log(V[:,:,2]/V[:,:,1])
def normalize(a):
 a=a-a.mean(1,keepdims=True)
 norm=np.sqrt((a*a).sum(1))
 return a/np.maximum(norm[:,None],1e-12),norm
U,un=normalize(X);L,ln=normalize(Yw)
def lead(u,l,k):
 return (u[:,:-k]*l[:,k:]-l[:,:-k]*u[:,k:]).sum(1)
s=np.array([[1.,0,0]]); t0=np.array([[0.,0,1.]])
assert lead(s,t0,2)[0]==1 and lead(t0,s,2)[0]==-1
assert np.array_equal(lead(U,U,1),np.zeros(len(U)))
static=np.c_[static,X.mean(1),Yw.mean(1),un,ln,(U*L).sum(1)]
ordered=np.column_stack([lead(U,L,k) for k in (1,3,6)])
perm=np.argsort(np.random.default_rng(34131).random(U.shape),axis=1)
Up=np.take_along_axis(U,perm,axis=1); Lp=np.take_along_axis(L,perm,axis=1)
assert np.allclose((Up*Lp).sum(1),(U*L).sum(1),rtol=0,atol=1e-12)
control=np.column_stack([lead(Up,Lp,k) for k in (1,3,6)])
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
 sample=np.random.default_rng(34132).integers(0,n,(2000,n))
 yp,yn,dp,dn=cells[:,sample].sum(axis=2)
 return float(np.quantile(50*(dp/yp+dn/yn),.05))
def assess(p):
 return dict(ba=ba(p,Y),paired_lower95_pp=lower(p),by_year={yr:ba(p[(tm>=at(yr))&(tm<at(yr+1))],Y[(tm>=at(yr))&(tm<at(yr+1))]) for yr in (2020,2021)},
  flips=int((p!=base).sum()),repairs=int(((p==Y)&(base!=Y)).sum()),harms=int(((p!=Y)&(base==Y)).sum()))
out={k:assess(p) for k,p in {"TWIN":base,"static":fit(static),"lead_lag":fit(np.c_[static,ordered]),"permuted":fit(np.c_[static,control])}.items()}
print(json.dumps(dict(train=int(tr.sum()),monitor=int(te.sum()),monitor_labels_match=True,bank_logical_sha256="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0",input_sha256=files,results=out),indent=2))

