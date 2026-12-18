"""BTC H+1 past-only zero-volume punctuation; see locked PROTOCOL.md."""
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
 p=pd.read_csv(root/"input"/f"BTCUSD_bitstamp_1min_{yr}.csv.gz", usecols=["datetime_utc","close","volume"])
 ts=pd.to_datetime(p.pop("datetime_utc"),utc=True).astype("int64").to_numpy()//10**9
 assert np.all(np.diff(ts)>0) and at(yr)<=ts[0]<=ts[-1]<at(yr+1)
 parts.append(p.set_axis(ts))
mv=pd.concat(parts)
cl=mv.close
assert cl.index.is_unique
with np.load(bank) as z:t,y,bc,pr=[z[x] for x in ("t","y","cut","prior")]
assert np.all(t%3600==0) and t.max()<at(2022)
grid=t[:,None]-3660-60*60+60*np.arange(61)
assert (grid.max(1)==t-3660).all()
P=cl.reindex(grid.ravel()).to_numpy().reshape(-1,61)
V=mv.volume.reindex(grid[:,1:].ravel()).to_numpy().reshape(-1,60)
keep=np.isfinite(P).all(1)&(P>0).all(1)&np.isfinite(V).all(1)&(V>=0).all(1)
yr_counts={str(yr):int(((t>=at(yr))&(t<at(yr+1))&~keep).sum()) for yr in range(2017,2022)}
t,y,bc,pr,P,V=[a[keep] for a in (t,y,bc,pr,P,V)]
r=np.diff(np.log(P),axis=1)
static=[];real=[];shift=[]
def normalized(a,b):return np.divide(a,b,out=np.zeros_like(a),where=b>0)
def restart(r, present):
 mark=present[:,1:] & ~present[:,:-1]
 sr=r[:,1:]
 mag=np.abs(r).sum(1)
 return [mark.mean(1),normalized(np.sum(sr*mark,axis=1),mag),
         normalized(np.sum(np.abs(sr)*mark,axis=1),mag)]
probe=restart(np.array([[0.,2.,-3.,1.]]),np.array([[False,True,True,True]]))
assert np.allclose([a.item() for a in probe],[1/3,1/3,1/3])
for w in (15,60):
 a=r[:,-w:];v=V[:,-w:];active=v>0
 static.extend([(~active).mean(1),np.log1p(v).mean(1),normalized(a.sum(1),np.abs(a).sum(1))])
 real.extend(restart(a,active))
 shift.extend(restart(a,np.roll(active,w//3,axis=1)))
X=np.column_stack(static)
tr=t<at(2020); te=~tr
variants={"static":X,"true_restart":np.c_[X,*real],"shifted_restart":np.c_[X,*shift]}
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
                vs_cut=pair(p,base),vs_static=pair(p,PRED["static"]))
out=dict(any_last_hour_zero={yr:int(((t>=at(yr))&(t<at(yr+1))&(V==0).any(1)).sum()) for yr in range(2017,2022)},train=int(tr.sum()),monitor=int(te.sum()),missing=yr_counts,close_label_check=proof_match,
         rows=rows)
print(json.dumps(out,indent=2))
