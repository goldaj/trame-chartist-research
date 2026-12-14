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
 for l,r in zip(boundaries[:-2],boundaries[2:]):
  if r-l==120 and tt[l]%7200==0 and tt[r-1]-tt[l]==7140:
   bank[int(tt[l])]=pr[r-1,1]-pr[l,0]
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
z=np.load(pred);t=z['t'];assert max(t)<1640995200 and np.all(np.diff(t)>0)
y,p,s=z['y'].astype(bool),z['additive'],z['prior'];B=p>s;o=t-86400;assert np.all(o%86400==0)
X=np.array([[bank.get(int(v)-j*3600,np.nan) for j in range(24,10,-2)] for v in o])
J=np.isfinite(X).all(1); X=X[J];M=o.astype('datetime64[s]').astype('datetime64[M]');L=logit(np.clip(p,1e-8,1-1e-8))
def parse(w, strict):
 old=[]
 for i in range(2,len(w)):
  v=w[i-2:i+1]; a=np.abs(v)
  if len(set(a))!=3:continue
  q=float(sum(v)); sq=float(sum(v*np.abs(v))); rank=tuple(np.argsort(a))
  f=next((x for x in old if x[0]<=i-3 and (not strict or x[1]==rank)),None)
  if f is not None:
   return i+1,f[0]+1,np.sign(q-f[2]),np.sign(q),np.sign(q+f[2]),np.sign(sq-f[3])
  old.append((i,rank,q,sq))
 return None
assert parse([-3,-3,-2,-1,-3,-2,1],True)==(7,4,1,-1,-1,1)
T=[parse(w,True) for w in X]; D=np.array([v if v is not None else (0,0,0,0,0,0) for v in T]);emit=D[:,0]>0
def score(w,u):
 q=u>s;f=(q!=B)&(q==y);h=(q!=B)&(q!=y)
 Z=np.array([[int(sum(v&f&(y==c)))-int(sum(v&h&(y==c))) for c in (0,1)]+[sum(v&(y==c)) for c in (0,1)] for k in np.unique(M[w]) for v in [w&(M==k)]])
 rng=np.random.default_rng(42); R=Z[rng.integers(0,len(Z),(4096,len(Z)))].sum(1);ok=np.all(R[:,2:]>0,axis=1)
 return dict(ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),r=int(sum(w&f)),h=int(sum(w&h)),n=int(sum(w)),q05=float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),.05)),brier=float(np.square(u[w]-y[w]).mean()))
res={}; matched={}
for name,lo,cut in [('long',1483228800,1577836800),('near',1577836800,1609459200)]:
 train=(t[J]<cut)&(o[J]>=lo)&emit
 after=(o[J]>=cut)&emit
 arms={'TWIN':p}
 for j,k in [(2,'echo'),(3,'last'),(4,'sum'),(5,'square')]:
  v=D[:,j];sd=v[train].std();v=(v-v[train].mean())/(sd if sd else 1); A0=v[train];P=L[J][train];Y=y[J][train]
  def loss(c):
   r=P+c*A0
   return np.mean(np.logaddexp(0,r)-Y*r)+.03*c*c
  f=minimize_scalar(loss,method='bounded',bounds=(-10,10));assert f.success and abs(f.x)<9
  u=p.copy();u[np.flatnonzero(J)[after]]=expit(L[J][after]+v[after]*f.x);arms[k]=u
 if name=='long':
  mf=abs(p[J]-s[J]); high=mf>np.median(mf[train])
  changed=(arms['sum'][J]>s[J])!=B[J]
  year=o[J].astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
  for d in (0,1):
   for j in (0,1):
    for k in (-1,0,1):
     v=(B[J]==d)&(high==j)&(D[:,4]==k)&changed
     rows=[]
     for yr in (2020,2021):
      t0=v&(year==yr);rows.append([int(sum(t0)),int(sum(t0&(B[J]!=y[J])))])
     if rows[0][0] or rows[1][0]:matched[f'{d}/{j}/{k}']=rows
 res[name]={'train_emissions':int(sum(train))}
 for yr,a,b in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
  if a<cut:continue
  w=(o>=a)&(o<b);s0=w[J]&emit
  res[name][yr]={k:score(w,u) for k,u in arms.items()} | dict(emitted=int(sum(s0)),changed_sign=int(sum(s0&(D[:,2]!=D[:,5]))),lag3=int(sum(s0&(D[:,0]-D[:,1]==3))))
wt=sum(min(a[0],b[0]) for a,b in matched.values())
out={'cells':matched,'matched_weight':wt,'weighted_rate':[
 sum(min(a[0],b[0])*q[i][1]/q[i][0] for q in matched.values() for a,b in [q] if min(a[0],b[0])>0)/wt for i in (0,1)
 ] if wt else [None,None]}
res['overlap']=out
print(json.dumps(res))

