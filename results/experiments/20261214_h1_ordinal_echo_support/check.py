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
X=np.array([[bank.get(int(v)-j*3600,np.nan) for j in range(8,1,-1)] for v in o])
J=np.isfinite(X).all(1); X=X[J]
def parse(w, strict):
 old=[]
 for i in range(2,len(w)):
  v=w[i-2:i+1]; a=np.abs(v)
  if len(set(a))!=3:continue
  q=float(sum(v)); rank=tuple(np.argsort(a))
  f=next((x for x in old if x[0]<=i-3 and (not strict or x[1]==rank)),None)
  if f is not None:
   return i+1,f[0]+1,np.sign(q-f[2]),np.sign(q),np.sign(q+f[2])
  old.append((i,rank,q))
 return None
assert parse([-3,-3,-2,-1,-3,-2,1],True)==(7,4,1,-1,-1)
T=[parse(w,True) for w in X];U=[parse(w,False) for w in X]
year=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
month=o[J].astype('datetime64[s]').astype('datetime64[M]')
out={}
for yr in range(2017,2022):
 ix=np.flatnonzero(year[J]==yr)
 s=[i for i in ix if T[i] is not None]; u=[i for i in ix if U[i] is not None]
 out[yr]=dict(cut=int(sum(year==yr)),observed=len(ix),strict=len(s),witness=len(u),
      lag3=int(sum(T[i][0]-T[i][1]==3 for i in s)),lag4=int(sum(T[i][0]-T[i][1]==4 for i in s)),movedFront=int(sum(T[i][0]!=U[i][0] for i in s)),opposesSum=int(sum(T[i][2]*T[i][4]<0 for i in s)),
      opposesLast=int(sum(T[i][2]*T[i][3]<0 for i in s)),early=int(sum(T[i][0]==6 for i in s)),
      months=len(set(month[s])),monthsOpposeSum=len({month[i] for i in s if T[i][2]*T[i][4]<0}))
print(json.dumps(out))
