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
   bank[int(tt[l])]=(pr[l,0],pr[r-1,1])
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
z=np.load(pred);t=z['t'];assert max(t)<1640995200 and np.all(np.diff(t)>0)

y,p,s=z['y'].astype(bool),z['cut'],z['prior'];B=p>s;o=t-3600;M=o.astype('datetime64[s]').astype('datetime64[M]');L=logit(np.clip(p,1e-8,1-1e-8))
X=np.array([[bank.get(int(v)-j*300,(np.nan,)*2) for j in range(12,2,-1)] for v in o])
J=np.isfinite(X).all((1,2)); X=X[J]
from itertools import combinations
def overlaps(a,b):return max(a[0],b[0])<min(a[1],b[1])
def gap(a,b):return min(a[1],b[1])<max(a[0],b[0])
def parse(w):
 H=np.sort(w,axis=1);P=list(range(len(w)));env=list(H);out=[(0,0)]*4
 def root(i):
  while P[i]!=i:i=P[i]
  return i
 for k,c in enumerate(H):
  active=[j for j in range(k) if overlaps(H[j],c)]
  R={root(i) for i in active}
  L=k>=2 and not overlaps(H[k-1],H[k-2]) and k-1 in active and k-2 in active
  G=len(R)>=2
  bits=(L,L and gap(H[k-1],H[k-2]),G,G and any(gap(env[i],env[j]) for i,j in combinations(R,2)))
  for v,q in enumerate(bits):
   if q and not out[v][0]:out[v]=(k+1,int(np.sign(w[k,1]-w[k,0])))
  if R:env[k]=(min([c[0],*[env[i][0] for i in R]]),max([c[1],*[env[i][1] for i in R]]))
  for j in R:P[j]=k
 return out
fixture=np.array([[0,1],[0,1],[1,2],[2,3],[0,3]],float)
assert [v[0] for v in parse(fixture)]==[5,0,5,5]
rot=np.roll(X,5,axis=1)
assert np.all(np.sort(X[:,:,0],axis=1)==np.sort(rot[:,:,0],axis=1))
D=np.array([[parse(w)[3],parse(v)[3]] for w,v in zip(X,rot)])
for w,v,row in zip(X,rot,D):
 for z,(k,p0) in zip((w,v),row):
  if k:assert parse(z[:k])[3]==(k,p0)
def score(w,u):
 q=u>s;f=(q!=B)&(q==y);h=(q!=B)&(q!=y)
 Z=np.array([[int(sum(v&f&(y==c)))-int(sum(v&h&(y==c))) for c in (0,1)]+[sum(v&(y==c)) for c in (0,1)] for k in np.unique(M[w]) for v in [w&(M==k)]])
 rng=np.random.default_rng(42); R=Z[rng.integers(0,len(Z),(4096,len(Z)))].sum(1);ok=np.all(R[:,2:]>0,axis=1)
 return dict(ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),r=int(sum(w&f)),h=int(sum(w&h)),n=int(sum(w)),q05=float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),.05)),brier=float(np.square(u[w]-y[w]).mean()))



F=[D[:,0,1],D[:,1,1],np.sign((X[:,:,1]-X[:,:,0]).sum(1))]
common=(D[:,0,0]>0)&(D[:,1,0]>0)
train=(t[J]<1577836800)&(o[J]>=1483228800)&common
assert sum(train)>100
res={"train_common":int(sum(train))}
for yr,lo,hi in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
 w=(o>=lo)&(o<hi); v=w[J]; armed=v&common
 out={'CUT':score(w,p),'observed_emits':int(sum(v&(D[:,0,0]>0))),'rotated_emits':int(sum(v&(D[:,1,0]>0))),
      'common':int(sum(armed)),'different_slot_common':int(sum(armed&(D[:,0,0]!=D[:,1,0]))),'different_symbol_common':int(sum(armed&(D[:,0,1]!=D[:,1,1])))}
 for label,x in zip(('order','rotate','sum_body_sign'),F):
  q=(x-x[train].mean())/(x[train].std() or 1)
  p0=L[J][train];y0=y[J][train]
  def loss(c):
   g=p0+c*q[train];return float(np.mean(np.logaddexp(0,g)-y0*g)+.03*c*c)
  fit=minimize_scalar(loss,method='bounded',bounds=(-10,10));assert fit.success and abs(fit.x)<9
  ps=p.copy();ps[np.flatnonzero(J)[armed]]=expit(L[J][armed]+q[armed]*fit.x)
  out[label]=score(w,ps)
 res[str(yr)]=out
print(json.dumps(res))
