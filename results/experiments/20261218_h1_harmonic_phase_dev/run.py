"""Frozen harmonic relative phase H1 (2017–19 development only)."""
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
F=np.fft.rfft(r,axis=1)
strength=(np.abs(F)**2).sum(1)
P=np.maximum(strength,1e-12)
static=np.c_[r.sum(1),np.sqrt(np.mean(r*r,axis=1)),np.abs(F[:,[1,2,3,4,6]])**2/P[:,None]]
def fields(F):
 d=np.maximum(((np.abs(F)**2).sum(1))**1.5,1e-18)
 m=np.column_stack([F[:,k]**2*np.conj(F[:,2*k])/d for k in (1,2,3)])
 return np.c_[m.real,m.imag]
fx=np.arange(30)[None,:]-14
S=np.fft.rfft(fx,axis=1)
assert np.allclose(fields(S),fields(np.fft.rfft(np.roll(fx,7,axis=1),axis=1)),rtol=0,atol=1e-12)
assert np.allclose(fields(S),-fields(-S),rtol=0,atol=1e-12)
pure=np.zeros((1,16),complex);pure[0,1]=1
assert np.array_equal(fields(pure),np.zeros((1,6)))
gram=fields(F)
Fp=F.copy()
rng=np.random.default_rng(34201)
Fp[:,1:-1]=np.abs(F[:,1:-1])*np.exp(1j*rng.uniform(-np.pi,np.pi,F[:,1:-1].shape))
assert np.array_equal(Fp[:,[0,-1]],F[:,[0,-1]])
assert np.allclose(np.abs(Fp),np.abs(F),rtol=1e-12,atol=1e-12)
control=fields(Fp)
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
 sample=np.random.default_rng(34202).integers(0,n,(2000,n))
 yp,yn,dp,dn=cells[:,sample].sum(axis=2)
 return float(np.quantile(50*(dp/yp+dn/yn),.05))
pred={"CUT":base,"static":fit(static),"true_phase":fit(np.c_[static,gram]),"random_phase":fit(np.c_[static,control])}
out={k:{**assess(p),"paired_lower95_pp":paired_lower(p)} for k,p in pred.items()}
print(json.dumps(dict(train=int(tr.sum()),dev_2019=int(te.sum()),dev_labels_match=True,bank_sha256=bank_hash,input_sha256=files,results=out),indent=2))
