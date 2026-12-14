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
 x=pd.read_csv(f,usecols=['datetime_utc','open','close','volume']);d=pd.to_datetime(x.datetime_utc,utc=True)
 tt=d.to_numpy(dtype='datetime64[s]').astype('int64');assert np.all(np.diff(tt)>0) and np.all(tt%60==0) and max(tt)<1640995200
 pr=np.log(x[['open','close']].to_numpy());vol=x['volume'].to_numpy();assert np.isfinite(pr).all() and np.isfinite(vol).all() and min(vol)>=0
 boundaries=np.r_[0,np.flatnonzero(np.diff(tt//3600))+1,len(tt)]
 for l,r in zip(boundaries[:-2],boundaries[2:]):
  if r-l==120 and tt[l]%7200==0 and tt[r-1]-tt[l]==7140:
   bank[int(tt[l])]=(pr[r-1,1]-pr[l,0],vol[l:r].sum())
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
z=np.load(pred);t=z['t'];assert max(t)<1640995200 and np.all(np.diff(t)>0)
y,p,s=z['y'].astype(bool),z['additive'],z['prior'];B=p>s;o=t-86400;assert np.all(o%86400==0)
X=np.array([[bank.get(int(v)-j*3600,(np.nan,np.nan)) for j in range(24,8,-2)] for v in o])
J=np.isfinite(X).all((1,2)); X=X[J];M=o.astype('datetime64[s]').astype('datetime64[M]');L=logit(np.clip(p,1e-8,1-1e-8))


rc=np.abs(X[(t[J]<1577836800),:,0]);q=np.median(rc[rc>0])
assert q>0
def parse(w):
 for k in (4,8):
  if len(w)<k:break
  a=np.asarray(w[:k]).reshape(-1,2);v=a.sum(1);d=a[:,1]-a[:,0];h=k//4
  if not np.any(a):continue
  if not np.array_equal(v[:h][::-1],-v[h:]):continue
  fine=np.array_equal(a.ravel()[:k//2][::-1],-a.ravel()[k//2:])
  absolute=np.array_equal(np.abs(d[:h][::-1]),np.abs(d[h:]))
  signed=np.array_equal(d[:h][::-1],d[h:]);assert signed==fine and (not signed or absolute)
  # Intrapaire: signed mismatches are preserved by mirror, while coarse directional net is zero.
  f=float((d[h:]-d[:h][::-1]).sum()/max(1,np.abs(d).sum()))
  return (k,f,int(np.sign(w[k-1])),int(fine),int(absolute))
 return (0,0.,0,0,0)
assert parse([-2,-1,2,1])==(4,-1.,1,0,1)
assert parse([-2,-1,1,2])[3]==1
Q=np.sign(X[:,:,0]).astype(int)*(1+(np.abs(X[:,:,0])>q))
D=np.array([parse(w.tolist()) for w in Q])
for w,z in zip(Q.tolist(),D):
 if z[0]:assert np.array_equal(z,parse(w[:int(z[0])]))
def score(w,u):
 q=u>s;f=(q!=B)&(q==y);h=(q!=B)&(q!=y)
 Z=np.array([[int(sum(v&f&(y==c)))-int(sum(v&h&(y==c))) for c in (0,1)]+[sum(v&(y==c)) for c in (0,1)] for k in np.unique(M[w]) for v in [w&(M==k)]])
 rng=np.random.default_rng(42); R=Z[rng.integers(0,len(Z),(4096,len(Z)))].sum(1);ok=np.all(R[:,2:]>0,axis=1)
 return dict(ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),r=int(sum(w&f)),h=int(sum(w&h)),n=int(sum(w)),q05=float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),.05)),brier=float(np.square(u[w]-y[w]).mean()))


res={}
for name,lo,cut in [('long',1483228800,1577836800),('near',1577836800,1609459200)]:
 train=(t[J]<cut)&(o[J]>=lo)&(D[:,0]>0);after=(o[J]>=cut)&(D[:,0]>0)
 arms={'TWIN':p}
 for j,k in [(1,'detail'),(2,'last'),(3,'fine'),(4,'absolute'),(0,'age')]:
  v=D[:,j];sd=v[train].std();v=(v-v[train].mean())/(sd if sd else 1); a0=v[train];P=L[J][train];Y=y[J][train]
  def loss(c):
   r=P+c*a0
   return np.mean(np.logaddexp(0,r)-Y*r)+.03*c*c
  f=minimize_scalar(loss,method='bounded',bounds=(-10,10));assert f.success and abs(f.x)<9
  u=p.copy();u[np.flatnonzero(J)[after]]=expit(L[J][after]+v[after]*f.x);arms[k]=u
 res[name]={'train_emission':int(sum(train))}
 for yr,a,b in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
  if a<cut:continue
  w=(o>=a)&(o<b);s0=w[J]
  res[name][yr]={k:score(w,u) for k,u in arms.items()} | dict(covered=int(sum(s0)),emits=int(sum(s0&(D[:,0]>0))),
    early=int(sum(s0&(D[:,0]>0)&(D[:,0]<8))),fine_emits=int(sum(D[s0,3]!=0)),absolute_emits=int(sum(D[s0,4]!=0)))
assert abs(res['long'][2020]['TWIN']['ba']-.566956628277383)<1e-10
assert abs(res['long'][2021]['TWIN']['ba']-.5583846804397729)<1e-10
print(json.dumps(res))
