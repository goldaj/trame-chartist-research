"""Frozen inverse-letter stack grammar (2017–19 development only)."""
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
net=r.sum(1);tot=np.abs(r).sum(1)
ranks=rankdata(np.abs(r),axis=1)
band=1+(ranks>10).astype(int)+(ranks>20).astype(int)
letters=(np.sign(r)*band).astype("int8")
static=np.c_[*[np.sum(letters==k,axis=1) for k in (-3,-2,-1,1,2,3)],net,tot]
def summary(row, stack):
 q=[int(x) for x in row if x]
 out=[];counts=[0,0,0]
 if stack:
  for x in q:
   if out and out[-1]==-x:
    out.pop();counts[abs(x)-1]+=1
   else:out.append(x)
 else:
  for i in range(0,len(q),2):
   if i+1<len(q) and q[i]==-q[i+1]:counts[abs(q[i])-1]+=1
   else:out.extend(q[i:i+2])
 return counts+[len(out),out[-1] if out else 0,sum(abs(a)!=abs(b) for a,b in zip(out,out[1:]))]
assert summary([1,2,-2,-1],True)==[1,1,0,0,0,0]
assert summary([1,2,-2,-1],False)[3]==4
assert summary([-1,-2,2,1],True)==summary([1,2,-2,-1],True)
features=lambda x,stack:np.asarray([summary(a,stack) for a in x])
grammar=features(letters,True)
pair=features(letters,False)
perm=np.argsort(np.random.default_rng(28751).random(letters.shape),axis=1)
control=features(np.take_along_axis(letters,perm,axis=1),True)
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
 sample=np.random.default_rng(28752).integers(0,n,(2000,n))
 yp,yn,dp,dn=cells[:,sample].sum(axis=2)
 return float(np.quantile(50*(dp/yp+dn/yn),.05))
pred={"CUT":base,"static":fit(static),"stack":fit(np.c_[static,grammar]),"uncascaded_pairs":fit(np.c_[static,pair]),"permuted_stack":fit(np.c_[static,control])}
out={k:{**assess(p),"paired_lower95_pp":paired_lower(p)} for k,p in pred.items()}
print(json.dumps(dict(train=int(tr.sum()),dev_2019=int(te.sum()),dev_labels_match=True,bank_sha256=bank_hash,input_sha256=files,results=out),indent=2))
