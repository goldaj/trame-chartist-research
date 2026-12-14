import os,sys,hashlib,json
from pathlib import Path
import numpy as np,pandas as pd
from scipy.special import expit,logit
from scipy.optimize import minimize_scalar
base=Path(sys.argv[1]); pred=Path(sys.argv[2])
hashes=['4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e','5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822','0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c','cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532','3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70']
bank={}
for yr,h in zip(range(2017,2022),hashes):
 f=base/f'BTCUSD_bitstamp_1min_{yr}.csv.gz';assert hashlib.sha256(f.read_bytes()).hexdigest()==h
 x=pd.read_csv(f,usecols=['datetime_utc','open','close']);d=pd.to_datetime(x.datetime_utc,utc=True)
 tt=d.to_numpy(dtype='datetime64[s]').astype('int64');assert np.all(np.diff(tt)>0) and np.all(tt%60==0) and max(tt)<1640995200
 pr=np.log(x[['open','close']].to_numpy());assert np.isfinite(pr).all()
 boundaries=np.r_[0,np.flatnonzero(np.diff(tt//3600))+1,len(tt)]
 for l,r in zip(boundaries,boundaries[1:]):
  if r-l==60 and tt[l]%3600==0 and tt[r-1]-tt[l]==3540:
   bank[int(tt[l])]=pr[r-1,1]-pr[l,0]
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
z=np.load(pred);t=z['t'];assert max(t)<1640995200 and np.all(np.diff(t)>0)

o=t-3600
T0=1483228800;T1=1577836800
v=np.array([abs(x) for k,x in bank.items() if T0<=k and k+3600<T1 and x!=0])
q=np.quantile(v,[1/3,2/3]);assert q[0]>0 and q[1]>q[0]
X=np.array([[bank.get(int(v)-j*3600,np.nan) for j in range(9,1,-1)] for v in o])
J=np.isfinite(X).all(1); X=X[J]
rank=1+np.searchsorted(q,abs(X),side='left')
W=np.sign(X).astype(int)*rank
month=o[J].astype('datetime64[s]').astype('datetime64[M]')
year=o[J].astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
def costs(w):
 p=[x for x in w if x>0];n=[-x for x in w if x<0]
 if len(p)!=2 or len(n)!=2:return None
 cost=sum(abs(a-b) for a,b in zip(p,n))
 s=sum(abs(a-b) for a,b in zip(sorted(p),sorted(n)))
 return cost,s,int(np.sign((p[-1]-n[-1])-(p[0]-n[0])))
sh=[]
for w in W.tolist():
 a,b=costs(w[:4]),costs(w[4:])
 if a is None or b is None:sh.append((0,0,0,0,0,0));continue
 if a[0]<=1:sh.append((1,0,0,0,0,0));continue
 pres=b[0]<=1;agg=a[0]+b[0]<=2;so=b[1]<=1
 assert not agg or pres
 sh.append((1,1,int(pres),int(agg),int(so),int(pres and b[2]!=0)))
sh=np.array(sh);res={'train_hours':len(v)}
for y in (2020,2021):
 ix=year==y;k=sh[ix];obs=int(sum(ix))
 res[y]=dict(n=obs,complete_both=int(k[:,0].sum()),candidates=int(k[:,1].sum()),reset=int(k[:,2].sum()),
  cumulative_average=int(k[:,3].sum()),sorted_local=int(k[:,4].sum()),nonzero_reset=int(k[:,5].sum()),
  months_reset=len(set(month[ix][k[:,2]>0])),months_average=len(set(month[ix][k[:,3]>0])))
print(json.dumps(res))
