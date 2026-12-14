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
X=np.array([[bank.get(int(v)-j*3600,np.nan) for j in range(10,1,-1)] for v in o])
J=np.isfinite(X).all(1); X=X[J]
rank=1+np.searchsorted(q,abs(X),side='left')
W=np.sign(X).astype(int)*rank
month=o[J].astype('datetime64[s]').astype('datetime64[M]')
year=o[J].astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970


q=np.quantile(v,.25)
assert q>0
Q=np.where(np.abs(X)>q,np.sign(X),0).astype(int)
def parse(w,physical):
 prev=[]
 for j,x in enumerate(w):
  if not x:continue
  prev.append(j)
  if len(prev)<3:continue
  a,b,c=prev[-3:]
  if w[a]==w[c]==-w[b] and (not physical or c-a<=3):
   return c+1,w[c],c-a,int(np.sign(sum(w[:c+1])))
 return (0,0,0,0)
assert parse([-1,0,0,1,-1],True)[0]==0 and parse([-1,0,0,1,-1],False)[0]==5
Ds={}
for name,physical in [('physical',True),('activity',False)]:
 D=np.array([parse(w.tolist(),physical) for w in Q])
 for w,z in zip(Q.tolist(),D):
  if z[0]:assert np.array_equal(parse(w[:z[0]],physical),z)
 Ds[name]=D
def score(w,u):
 q=u>s;f=(q!=B)&(q==y);h=(q!=B)&(q!=y)
 Z=np.array([[int(sum(v&f&(y==c)))-int(sum(v&h&(y==c))) for c in (0,1)]+[sum(v&(y==c)) for c in (0,1)] for k in np.unique(M[w]) for v in [w&(M==k)]])
 rng=np.random.default_rng(42); R=Z[rng.integers(0,len(Z),(4096,len(Z)))].sum(1);ok=np.all(R[:,2:]>0,axis=1)
 return dict(ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),r=int(sum(w&f)),h=int(sum(w&h)),n=int(sum(w)),q05=float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),.05)),brier=float(np.square(u[w]-y[w]).mean()))



res={}
for yr,lo,cut,stop in [(2020,1483228800,1577836800,1609459200),(2021,1483228800,1577836800,1640995200)]:
 begin=1577836800 if yr==2020 else 1609459200
 w=(o>=begin)&(o<stop);v0=w[J]
 out={'CUT':score(w,p)}
 for name,D in Ds.items():
  train=(t[J]<cut)&(o[J]>=lo)&(D[:,0]>0);after=v0&(D[:,0]>0)
  p0=L[J][train];y0=y[J][train]
  q0={'emits':int(sum(after)),'early':int(sum(after&(D[:,0]<9)))}
  for label,col in [('ending_sign',1),('physical_span',2),('net',3),('age',0)]:
   x=D[:,col];mu=x[train].mean();sd=x[train].std();q=(x-mu)/(sd or 1)
   def loss(c):
    g=p0+c*q[train];return float(np.mean(np.logaddexp(0,g)-y0*g)+.03*c*c)
   fit=minimize_scalar(loss,method='bounded',bounds=(-10,10));assert fit.success and abs(fit.x)<9
   ps=p.copy();ps[np.flatnonzero(J)[after]]=expit(L[J][after]+q[after]*fit.x)
   q0[label]=score(w,ps)
  out[name]=q0
 a,b=(Ds[x] for x in ('physical','activity'));both=(a[:,0]>0)&(b[:,0]>0)
 assert np.all(b[a[:,0]>0,0]<=a[a[:,0]>0,0]) and np.all(b[a[:,0]>0,0]>0)
 out['both']=int(sum(v0&both));out['same_front']=int(sum(v0&both&(a[:,0]==b[:,0])));out['opposite_same']=int(sum(v0&both&(a[:,0]==b[:,0])&(a[:,1]!=b[:,1])))
 res[yr]=out
print(json.dumps(res))
