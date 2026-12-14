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

y,p,s=z['y'].astype(bool),z['cut'],z['prior'];B=p>s;o=t-3600;M=o.astype('datetime64[s]').astype('datetime64[M]');L=logit(np.clip(p,1e-8,1-1e-8))
T0=1483228800;T1=1577836800
v=np.array([abs(x) for k,x in bank.items() if T0<=k and k+3600<T1 and x!=0])
q=np.quantile(v,[1/3,2/3]);assert q[0]>0 and q[1]>q[0]
assert np.all(o%3600==0) and max(o)<1640991600
X=np.array([[bank.get(int(v)-j*3600,np.nan) for j in range(9,1,-1)] for v in o])
J=np.isfinite(X).all(1); X=X[J]
rank=1+np.searchsorted(q,abs(X),side='left')
W=np.sign(X).astype(int)*rank
month=o[J].astype('datetime64[s]').astype('datetime64[M]')
year=o[J].astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970

from math import gcd
q=np.median(v)
Q=np.sign(X).astype(int)*(1+(np.abs(X)>q))
def parse(w):
 U0=S0=0; prev=None; states=[]
 for i,s0 in enumerate(w,1):
  U0+=max(s0,0);S0+=abs(s0)
  denom=S0//gcd(U0,S0) if S0 else 0
  simple=0<U0<S0 and denom<=4
  if simple:
   if len(states)>0 and i>=4:
    U1,S1=prev
    errors=[u*S0-U0*s for u,s in states];val=sum(errors)
    return (i,int(np.sign(val)),int(np.sign(U0*S1-U1*S0)),int(np.sign(s0)),int(np.sign(2*U0-S0)),denom,int(min(errors)<0<max(errors)))
   prev=(U0,S0);states=[]
  elif prev is not None:states.append((U0,S0))
 return (0,0,0,0,0,0,0)
T=[]
for w in Q.tolist():
 z=parse(w);T.append(z)
 if z[0]:
  assert parse(w[:z[0]])==z
  mirrored=parse([-x for x in w]);assert mirrored[0]==z[0] and mirrored[-2:]==z[-2:] and np.array_equal(mirrored[1:5],-np.array(z[1:5]))
D=np.array(T); D=np.c_[D,-D[:,3]]
assert np.all((D[:,0]==0)|(D[:,6]>0)|(D[:,1]==D[:,7]))
def score(w,u):
 q=u>s;f=(q!=B)&(q==y);h=(q!=B)&(q!=y)
 Z=np.array([[int(sum(v&f&(y==c)))-int(sum(v&h&(y==c))) for c in (0,1)]+[sum(v&(y==c)) for c in (0,1)] for k in np.unique(M[w]) for v in [w&(M==k)]])
 rng=np.random.default_rng(42); R=Z[rng.integers(0,len(Z),(4096,len(Z)))].sum(1);ok=np.all(R[:,2:]>0,axis=1)
 return dict(ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),r=int(sum(w&f)),h=int(sum(w&h)),n=int(sum(w)),q05=float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),.05)),brier=float(np.square(u[w]-y[w]).mean()))


res={}
for name,lo,cut in [('long',1483228800,1577836800),('near',1577836800,1609459200)]:
 train=(t[J]<cut)&(o[J]>=lo)&(D[:,0]>0);after=(o[J]>=cut)&(D[:,0]>0)
 arms={'CUT':p}
 for j,m0,k in [(1,0,'all_excursion'),(1,6,'cross_area'),(7,6,'cross_negative_last'),(4,6,'cross_net')]:
  tr0=train&(D[:,m0]>0); act=after&(D[:,m0]>0)
  v=D[:,j];sd=v[tr0].std();v=(v-v[tr0].mean())/(sd if sd else 1); a0=v[tr0];P=L[J][tr0];Y=y[J][tr0]
  def loss(c):
   r=P+c*a0
   return np.mean(np.logaddexp(0,r)-Y*r)+.03*c*c
  f=minimize_scalar(loss,method='bounded',bounds=(-10,10));assert f.success and abs(f.x)<9
  u=p.copy();u[np.flatnonzero(J)[act]]=expit(L[J][act]+v[act]*f.x);arms[k]=u
 res[name]={'train_emission':int(sum(train))}
 for yr,a,b in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
  if a<cut:continue
  w=(o>=a)&(o<b);s0=w[J]
  res[name][yr]={k:score(w,u) for k,u in arms.items()} | dict(covered=int(sum(s0)),emits=int(sum(D[s0,0]>0)),
    early=int(sum((D[s0,0]>0)&(D[s0,0]<8))),opp_shift=int(sum(D[s0,1]*D[s0,2]<0)),opp_last=int(sum(D[s0,1]*D[s0,3]<0)),crossing=int(sum(D[s0,6]>0)),crossing_non_alias=int(sum((D[s0,6]>0)&(D[s0,1]!=D[s0,7]))))
assert abs(res['long'][2020]['CUT']['ba']-.5681858784224318)<1e-10
assert abs(res['long'][2021]['CUT']['ba']-.5381322186343327)<1e-10
print(json.dumps(res))
