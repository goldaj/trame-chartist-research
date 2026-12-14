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
def block(w):
 P=[v for v in w if v>0]; N=[-v for v in w if v<0]
 if len(P)!=2 or len(N)!=2:return None
 d=[a-b for a,b in zip(P,N)]
 return sum(map(abs,d)),sum(abs(a-b) for a,b in zip(sorted(P),sorted(N))),int(np.sign(d[1]-d[0])),int(np.sign(sum(d))),int(np.sign(w[-1]))
def feature(w):
 a,b=block(w[:4]),block(w[4:])
 if a is None or b is None or a[0]<=1:return [False,False,False,False,0,0,0]
 return [True,b[0]<=1,b[1]<=1,a[0]+b[0]<=2,*b[2:]]
D=np.array([feature(w) for w in W.tolist()])
assert np.all(D[:,3]<=D[:,1]) and np.all(D[:,1]<=D[:,2])
def score(w,u):
 q=u>s;f=(q!=B)&(q==y);h=(q!=B)&(q!=y)
 Z=np.array([[int(sum(v&f&(y==c)))-int(sum(v&h&(y==c))) for c in (0,1)]+[sum(v&(y==c)) for c in (0,1)] for k in np.unique(M[w]) for v in [w&(M==k)]])
 rng=np.random.default_rng(42); R=Z[rng.integers(0,len(Z),(4096,len(Z)))].sum(1);ok=np.all(R[:,2:]>0,axis=1)
 return dict(ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),r=int(sum(w&f)),h=int(sum(w&h)),n=int(sum(w)),q05=float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),.05)),brier=float(np.square(u[w]-y[w]).mean()))

res={}
for name,lo,cut in [('long',1483228800,1577836800),('near',1577836800,1609459200)]:
 train=(t[J]<cut)&(o[J]>=lo);after=(o[J]>=cut)
 arms={'CUT':p}
 for j,m,k in [(4,1,'reset'),(5,1,'net_same_mask'),(6,1,'last_same_mask'),(4,0,'all_candidates')]:
  fit_mask=train&(D[:,m]>0); act=after&(D[:,m]>0)
  v=D[:,j];sd=v[fit_mask].std();v=(v-v[fit_mask].mean())/(sd if sd else 1); a0=v[fit_mask];P=L[J][fit_mask];Y=y[J][fit_mask]
  def loss(c):
   r=P+c*a0
   return np.mean(np.logaddexp(0,r)-Y*r)+.03*c*c
  f=minimize_scalar(loss,method='bounded',bounds=(-10,10));assert f.success and abs(f.x)<9
  u=p.copy();u[np.flatnonzero(J)[act]]=expit(L[J][act]+v[act]*f.x);arms[k]=u
 res[name]={'train_reset':int(sum(train&(D[:,1]>0))), 'train_candidates':int(sum(train&(D[:,0]>0)))}
 for yr,a,b in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
  if a<cut:continue
  w=(o>=a)&(o<b);s0=w[J]
  scores={k:score(w,u) for k,u in arms.items()}
  candidate_indices=np.flatnonzero(J)[D[:,0]>0]
  allowed=np.zeros(len(t),bool);allowed[candidate_indices]=True
  wt=np.where(y,50/sum(w&y),50/sum(w&~y))*w
  gains=np.where(B!=y,wt,-wt);base=float(wt[B==y].sum())
  for k,u in arms.items():
   flip=(u>s)!=B; assert not np.any(flip&~allowed)
   rg=np.random.default_rng(17); null=np.full(4096,base)
   for mo in np.unique(M[w&allowed]):
    for d in (0,1):
     ix=np.flatnonzero(w&allowed&(M==mo)&(B==d));n=int(sum(flip[ix]))
     if n: null+=np.array([gains[rg.choice(ix,n,replace=False)].sum() for _ in range(len(null))])
   scores[k]['null_ge']=float(np.mean(null>=100*scores[k]['ba']-1e-10))
  res[name][yr]=scores | dict(covered=int(sum(s0)),support=D[s0,:4].sum(0).tolist())
print(json.dumps(res))
