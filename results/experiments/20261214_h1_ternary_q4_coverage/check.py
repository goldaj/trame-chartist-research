import os,sys,hashlib,json
from pathlib import Path
import numpy as np,pandas as pd
from scipy.special import expit,logit
from scipy.optimize import minimize_scalar
base=Path(sys.argv[1])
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

def parse(w):
 for k in (6,9):
  if len(w)<k:break
  A=[w[z:k:3] for z in range(3)];u=[sum(v) for v in A]
  if u[0] and u[0]==u[1]==u[2]:
   a,b,c=(sum(i*x for i,x in enumerate(z)) for z in A)
   p=int(np.sign((a-b)*(b-c)*(c-a)))
   return k,p
 return (0,0)
t0,t1,t2=1483228800,1577836800,1640995200
fit=np.array([abs(v) for t,v in bank.items() if t0<=t and t+3600<t1 and v!=0])
o=np.arange(t1,t2,3600);X=np.array([[bank.get(int(v)-j*3600,np.nan) for j in range(10,1,-1)] for v in o])
J=np.isfinite(X).all(1); X=X[J];o=o[J];out={}
for n in (2,4):
 q=np.quantile(fit,np.arange(1,n)/n)
 assert np.all(np.diff(q)>0)
 Q=np.sign(X).astype(int)*(1+np.searchsorted(q,abs(X),side='left'))
 D=np.array([parse(w) for w in Q.tolist()])
 for w,(k,p) in zip(Q.tolist(),D):
  if k:assert parse(w[:k])==(k,p)
 out[n]={y:dict(n=int(sum(mask)),closes=int(sum(mask&(D[:,0]>0))),oriented=int(sum(mask&(D[:,1]!=0))),early_oriented=int(sum(mask&(D[:,0]==6)&(D[:,1]!=0)))) for y,mask in [(2020,o<1609459200),(2021,o>=1609459200)]}
print(json.dumps(out))
