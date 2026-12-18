"""BTC early-era paired test: frozen calendar dates, a new price-only baseline."""
import json,sys
from pathlib import Path
import numpy as np,pandas as pd
from scipy.special import expit
from scipy.optimize import minimize
clock=lambda y:np.datetime64(f"{y}-01-01","s").astype("int64")
root=Path(sys.argv[1])
series=[]
for yr in range(2013,2019):
 r=pd.read_csv(root/"input"/f"BTCUSD_bitstamp_1min_{yr}.csv.gz",usecols=["datetime_utc","close"])
 sec=pd.to_datetime(r.datetime_utc,utc=True).astype("int64").to_numpy()//10**9
 assert (np.diff(sec)>0).all() and clock(yr)<=sec[0]<=sec[-1]<clock(yr+1)
 series.append(pd.Series(r.close.to_numpy(),index=sec))
s=pd.concat(series)
t=np.arange(clock(2014),clock(2019),86400)
closes=s.reindex((t[:,None]-60-np.arange(8)*86400).ravel()).to_numpy().reshape(-1,8)
halves=s.reindex((t[:,None]-86400-60-np.arange(49)*1800).ravel()).to_numpy().reshape(-1,49)
ok=(np.isfinite(closes)&(closes>0)).all(axis=1)&(np.isfinite(halves)&(halves>0)).all(axis=1)
closes,halves,t=closes[ok],halves[ok],t[ok]
D=np.diff(np.log(closes[:,1:]),axis=1)*-1
assert np.array_equal(halves[:,0],closes[:,1]) and np.array_equal(halves[:,-1],closes[:,2])
R=np.diff(np.log(halves[:,::-1]),axis=1)
R=R/np.maximum(np.abs(R).sum(axis=1,keepdims=True),1e-12)
y=closes[:,0]>closes[:,1]
tr=t<clock(2017);mo=~tr
feat=np.c_[D[:,0],D[:,:3].sum(1),D.sum(1),np.abs(D).mean(1),np.sign(D).mean(1)]
def fit(F,offset):
 mu=F[tr].mean(0);sd=F[tr].std(0)
 A=np.c_[np.ones(len(F)),(F-mu)/np.maximum(sd,1e-12)]
 def obj(b):
  z=offset[tr]+A[tr]@b
  return float(np.mean(np.logaddexp(0,z)-y[tr]*z)+.05*b[1:]@b[1:]),A[tr].T@(expit(z)-y[tr])/tr.sum()+np.r_[0,.1*b[1:]]
 q=minimize(obj,np.zeros(A.shape[1]),method="BFGS",jac=True)
 assert q.success
 return offset+A@q.x
base=fit(feat,np.zeros(len(feat)))
# A fixed threshold subtracts train log-odds after logistic fitting.
p=y[tr].mean()
off=base-np.log(p/(1-p))
def cubic(U):
 sign=np.sign(U[:,2:]*U[:,1:-1]*U[:,:-2])
 w=np.abs(U[:,2:])+np.abs(U[:,1:-1])+np.abs(U[:,:-2])
 z=(sign*w).sum(1)/np.maximum(w.sum(1),1e-12)
 # Same grammar as the later experiment, with earlier price-only offset.
 return np.c_[R.sum(1),z,z*off]
rp=np.random.default_rng(81531).permutation(48)
# Apply the balanced prior exactly once: fit adjustment on top of raw
# probability score, then reuse the baseline threshold.
pp=np.log(p/(1-p))
P={"early_baseline":off>0,"ordered":fit(cubic(R),base)-pp>0,
   "permuted":fit(cubic(R[:,rp]),base)-pp>0,"normalized_daily_net":fit(R.sum(1)[:,None],base)-pp>0}
ref=P["early_baseline"]
def ba(p,q):
 return (p[q].mean()+(~p[~q]).mean())/2
def report(F):
    p=F[mo];b=ref[mo];q=y[mo];tt=t[mo]
    delta=(p==q).astype(int)-(b==q)
    _,I=np.unique(tt//604800,return_inverse=True)
    A=np.stack([np.bincount(I,weights=delta*(q==k)) for k in (True,False)])
    D=np.stack([np.bincount(I,weights=q==k) for k in (True,False)])
    g=np.random.default_rng(2026121804).integers(0,D.shape[1],size=(1200,D.shape[1]))
    iv=np.quantile((A[:,g].sum(2)/D[:,g].sum(2)).mean(0),[.025,.975])
    return dict(ba=ba(p,q),ci=iv.tolist(),repairs=int((delta>0).sum()),harms=int((delta<0).sum()),
      annual=[ba(p[tt<clock(2018)],q[tt<clock(2018)]),ba(p[tt>=clock(2018)],q[tt>=clock(2018)])])
print(json.dumps(dict(train=int(tr.sum()),monitor=int(mo.sum()),omitted=int((~ok).sum()),
 rows={k:report(v) for k,v in P.items()}),indent=2))
