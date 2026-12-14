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
 x=pd.read_csv(f,usecols=['datetime_utc','open','close','high','low','volume']);d=pd.to_datetime(x.datetime_utc,utc=True)
 tt=d.to_numpy(dtype='datetime64[s]').astype('int64');assert np.all(np.diff(tt)>0) and np.all(tt%60==0) and max(tt)<1640995200
 pr=np.log(x[['open','close','high','low']].to_numpy());vol=x['volume'].to_numpy();assert np.isfinite(pr).all() and np.isfinite(vol).all() and min(vol)>=0
 boundaries=np.r_[0,np.flatnonzero(np.diff(tt//300))+1,len(tt)]
 for l,r in zip(boundaries,boundaries[1:]):
  if r-l==5 and tt[l]%300==0 and tt[r-1]-tt[l]==240:
   bank[int(tt[l])]=(pr[r-1,1]-pr[l,0],vol[l:r].sum(),pr[l:r,2].max()-pr[l:r,3].min())
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
z=np.load(pred);t=z['t'];assert max(t)<1640995200 and np.all(np.diff(t)>0)

y,p,s=z['y'].astype(bool),z['cut'],z['prior'];B=p>s;o=t-3600;M=o.astype('datetime64[s]').astype('datetime64[M]');L=logit(np.clip(p,1e-8,1-1e-8))
X=np.array([[bank.get(int(v)-j*300,(np.nan,)*3) for j in range(12,2,-1)] for v in o])
J=np.isfinite(X).all((1,2)); X=X[J]
def cycle(v):
 def edge(a,b):
  dd=np.sign(v[a]-v[b]);n=int(sum(dd>0));q=int(sum(dd<0))
  return 1 if n>=2 else (-1 if q>=2 else 0)
 s=[edge(a,b) for a,b in [(0,1),(1,2),(2,0)]]
 return s[0] if s[0] and s.count(s[0])==3 else 0
assert cycle(np.array([[3,1,2],[2,3,1],[1,2,3]]))==1
assert cycle(np.array([[3,1,2],[2,3,1],[1,2,3]])[::-1])==-1
def parse(x):
 for k in range(3,len(x)+1):
  z=x[k-3:k].copy();z[:,0]=np.abs(z[:,0]);u=cycle(z)
  if u:
   r=x[k-3:k,0]
   return (k,u,int(np.sign(r.sum())),int(np.sign(r[-1])),int(np.sign(z[-1,0]-z[0,0])))
 return (0,0,0,0,0)
D=np.array([parse(x) for x in X])
for v,z in zip(X,D):
 if z[0]:assert np.array_equal(parse(v[:z[0]]),z)
def score(w,u):
 q=u>s;f=(q!=B)&(q==y);h=(q!=B)&(q!=y)
 Z=np.array([[int(sum(v&f&(y==c)))-int(sum(v&h&(y==c))) for c in (0,1)]+[sum(v&(y==c)) for c in (0,1)] for k in np.unique(M[w]) for v in [w&(M==k)]])
 rng=np.random.default_rng(42); R=Z[rng.integers(0,len(Z),(4096,len(Z)))].sum(1);ok=np.all(R[:,2:]>0,axis=1)
 return dict(ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),r=int(sum(w&f)),h=int(sum(w&h)),n=int(sum(w)),q05=float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),.05)),brier=float(np.square(u[w]-y[w]).mean()))



res={}
active=D[:,0]>0
for name,lo,cut in [('long',1483228800,1577836800),('near',1577836800,1609459200)]:
 train=(t[J]<cut)&(o[J]>=lo)&active;after=(o[J]>=cut)&active
 arms={'CUT':p}
 for j,k in [(1,'orientation'),(2,'net'),(3,'last'),(4,'magnitude_order'),(0,'age')]:
  if sum(train)<40:continue
  v=D[:,j];sd=v[train].std();v=(v-v[train].mean())/(sd if sd else 1); a0=v[train];P=L[J][train];Y=y[J][train]
  def loss(c):
   r=P+c*a0
   return np.mean(np.logaddexp(0,r)-Y*r)+.03*c*c
  f=minimize_scalar(loss,method='bounded',bounds=(-10,10));assert f.success and abs(f.x)<9
  u=p.copy();u[np.flatnonzero(J)[after]]=expit(L[J][after]+v[after]*f.x);arms[k]=u
 res[name]={'train_active':int(sum(train))}
 for yr,a,b in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
  if a<cut:continue
  w=(o>=a)&(o<b);s0=w[J]
  res[name][yr]={k:score(w,u) for k,u in arms.items()} | dict(covered=int(sum(s0)),emits=int(sum(D[s0,0]>0)),
    early=int(sum(active[s0]&(D[s0,0]<10))),active=int(sum(active[s0])),opp_net=int(sum(D[s0,1]*D[s0,2]<0)))
assert abs(res['long'][2020]['CUT']['ba']-.5681858784224318)<1e-10
assert abs(res['long'][2021]['CUT']['ba']-.5381322186343327)<1e-10
print(json.dumps(res))
