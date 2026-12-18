"""BTC H+1 closed-hour Lyndon grammar; see frozen PROTOCOL.md."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler

root, bank = map(Path, sys.argv[1:3])
assert hashlib.sha256(bank.read_bytes()).hexdigest()=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
at=lambda yr:int(np.datetime64(f"{yr}-01-01","s").astype(int))
parts=[]
for yr in range(2017,2022):
 p=pd.read_csv(root/"input"/f"BTCUSD_bitstamp_1min_{yr}.csv.gz", usecols=["datetime_utc","close"])
 ts=pd.to_datetime(p.pop("datetime_utc"),utc=True).astype("int64").to_numpy()//10**9
 assert np.all(np.diff(ts)>0) and at(yr)<=ts[0]<=ts[-1]<at(yr+1)
 parts.append(p.set_axis(ts))
mv=pd.concat(parts)
cl=mv.close
assert cl.index.is_unique
with np.load(bank) as z:t,y,bc,pr=[z[x] for x in ("t","y","cut","prior")]
assert np.all(t%3600==0) and t.max()<at(2022)

# Per bank, t indexes the end of the prediction interval, not origin.
end=t-3660
off=np.arange(-3600,1,120)
C=cl.reindex((end[:,None]+off[None,:]).ravel()).to_numpy().reshape(len(t),len(off))
keep=np.isfinite(C).all(1)&(C>0).all(1)
coverage={str(yr):int(((t>=at(yr))&(t<at(yr+1))&keep).sum()) for yr in range(2017,2022)}
t,y,bc,pr,C=[a[keep] for a in (t,y,bc,pr,C)]
tr=t<at(2020);te=~tr
target=cl.reindex(t[te]-60).to_numpy()
assert np.isfinite(target).all() and np.array_equal(target>C[te,-1],y[te])
r=np.diff(np.log(C),axis=1)
word=(np.sign(r)+1).astype(np.int8)
ret=np.clip(np.log(C[:,-1]/C[:,0]),-.25,.25)
base_x=np.c_[ret,np.abs(ret),(word==0).mean(1),(word==1).mean(1)]
def duval(a):
 n=len(a)
 i=0
 L=[]
 while i<n:
  j,k=i+1,i
  while j<n and a[k]<=a[j]:
   k=i if a[k]<a[j] else k+1
   j+=1
  d=j-k
  while i<=k:
   L.append(d);i+=d
 return L
assert duval([0,1,0,1])==[2,2] and duval([2,2,2])==[1,1,1] and duval([0,1,2])==[3]
def feats(z):
 def row(a):
  L=duval(a.tolist())
  assert sum(L)==len(a)
  return [len(L),max(L),L[0],L[-1],L.count(1)/len(L),sum(d*d for d in L)/len(L)]
 return np.c_[base_x,np.array([row(a) for a in z])]
rng=np.random.default_rng(363181)
perm=np.argsort(rng.random(word.shape),axis=1)
variants={"move_control":base_x,"lyndon":feats(word),
          "reversed":feats(word[:,::-1]),"permuted":feats(np.take_along_axis(word,perm,axis=1))}
def logit(p):
 p=np.clip(p,1e-8,1-1e-8)
 return np.log(p/(1-p))
score=logit(bc)-logit(pr)
PRED={}
for k,x in variants.items():
 s=StandardScaler().fit(x[tr]); x=s.transform(x)
 X=x[tr]
 def obj(b):
  z=score[tr]+X@b
  return float(np.mean(np.logaddexp(0,z)-y[tr]*z)+.05*np.dot(b,b)),X.T@(expit(z)-y[tr])/len(z)+.1*b
 fit=minimize(obj,np.zeros(X.shape[1]),method="BFGS",jac=True)
 assert fit.success
 PRED[k]=score[te]+x[te]@fit.x>0
base=bc[te]>pr[te]; Y=y[te]; TT=t[te]
YY=cl.reindex(TT-60).to_numpy()>cl.reindex(TT-3660).to_numpy()
proof_match=float((YY==Y).mean())
assert proof_match==1.0
day=TT//86400; _,ix=np.unique(day,return_inverse=True)
rng=np.random.default_rng(183900)
draw=rng.integers(0,max(ix)+1,size=(1000,max(ix)+1))
def ba(p,sel):
 return float(.5*(p[sel&Y].mean()+(~p[sel&~Y]).mean()))
def pair(p,b):
 ok=p==Y; flips=p!=b; delta=ok.astype(int)-(b==Y)
 num=np.stack([np.bincount(ix,weights=delta*(Y==k),minlength=max(ix)+1) for k in (0,1)])
 den=np.stack([np.bincount(ix,weights=Y==k,minlength=max(ix)+1) for k in (0,1)])
 ci=np.quantile((num[:,draw].sum(-1)/den[:,draw].sum(-1)).mean(0),[.025,.975])
 return dict(lift=float(ba(p,np.ones(len(p),bool))-ba(b,np.ones(len(b),bool))),ci=ci.tolist(),
             changes=int(flips.sum()),repairs=int((flips&ok).sum()),harms=int((flips&~ok).sum()))
rows={}
for k,p in {"CUT":base,**PRED}.items():
 rows[k]=dict(ba=ba(p,np.ones(len(p),bool)),by_year={yr:ba(p,(TT>=at(yr))&(TT<at(yr+1))) for yr in (2020,2021)},
                vs_cut=pair(p,base),vs_movement=pair(p,PRED["move_control"]))
out=dict(coverage=coverage,train=int(tr.sum()),monitor=int(te.sum()),close_label_check=proof_match,rows=rows)
print(json.dumps(out,indent=2))
