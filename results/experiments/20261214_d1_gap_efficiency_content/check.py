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
 for l,r in zip(boundaries[:-3],boundaries[3:]):
  if r-l==180 and tt[l]%10800==0 and tt[r-1]-tt[l]==10740:
   bank[int(tt[l])]=pr[r-1,1]-pr[l,0]
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
z=np.load(pred);t=z['t'];assert max(t)<1640995200 and np.all(np.diff(t)>0)
y,p,s=z['y'].astype(bool),z['additive'],z['prior'];B=p>s;o=t-86400;assert np.all(o%86400==0)
X=np.array([[bank.get(int(v)-j*3600,np.nan) for j in range(24,6,-3)] for v in o])
J=np.isfinite(X).all(1); X=X[J];M=o.astype('datetime64[s]').astype('datetime64[M]');L=logit(np.clip(p,1e-8,1-1e-8))
def process(w):
 lo=hi=h=init=L=H=sg=old=first=back=done=ft=bt=term=0; gap=set()
 for i,x in enumerate(w,1):
  h+=x
  if not init:
   if h>=hi+2 or h<=lo-2:
    init=i;sg=1 if h>hi else -1;old=hi if sg>0 else lo
    L,H=sorted((h,old));gap=set(range(L+1,H))
   lo=min(lo,h);hi=max(hi,h);continue
  if h<L or h>H:break
  sign=int(x>0)-int(x<0)
  if h==old and not back:back,bt=i,sign
  if h in gap:
   gap.remove(h)
   if not first:first,ft=i,sign
   if not gap and not done:done,term=i,sign
 if not done:return (0,0.,0.,0.),(0,0,0,0),init
 walk=np.asarray(w[init:done]);D=abs(sum(walk));L0=sum(abs(walk));turn=sum(walk[1:]*walk[:-1]<0)
 assert 0<D<=L0
 return (term,term*D/L0,term/(1+turn),term*(turn==0)),(done,done,done,done),init
assert process([-2,1,-3,-3,-3,-3])==((1,1.,1.,1),(2,2,2,2),1)
assert process([3,-1,1,-2,-3,-3])[0][1] == -.5
assert process([1,-2,-3,-3,-3,-3])[1][0]==0
def score(w,u):
 q=u>s;f=(q!=B)&(q==y);h=(q!=B)&(q!=y)
 Z=np.array([[int(sum(v&f&(y==c)))-int(sum(v&h&(y==c))) for c in (0,1)]+[sum(v&(y==c)) for c in (0,1)] for k in np.unique(M[w]) for v in [w&(M==k)]])
 rng=np.random.default_rng(42); R=Z[rng.integers(0,len(Z),(4096,len(Z)))].sum(1);ok=np.all(R[:,2:]>0,axis=1)
 return dict(ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),r=int(sum(w&f)),h=int(sum(w&h)),n=int(sum(w)),q05=float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),.05)),brier=float(np.square(u[w]-y[w]).mean()))
ans={}
for name,lo,cut in [('long',1483228800,1577836800),('near',1577836800,1609459200)]:
 tr=(t[J]<cut)&(o[J]>=lo); te=o[J]>=cut
 A=np.abs(X); thresholds=np.quantile(A[tr][A[tr]>0],[1/3,2/3])
 K=np.digitize(A,thresholds)+1; S=np.sign(X).astype(int)
 parsed=[process(w) for w in (S*K).tolist()]
 F=np.array([v[0] for v in parsed]);C=np.array([v[1] for v in parsed]);I0=np.array([v[2] for v in parsed])
 assert 24*3600-6*10800==6*3600
 pp={'twin':p}
 for j,k in enumerate(['sign','efficiency','turns','straight']):
  v=F[:,j];train=tr&(C[:,j]>0); act=te&(C[:,j]>0);sd=v[train].std();v=(v-v[train].mean())/(sd if sd else 1); A0=v[train];P=L[J][train];Y=y[J][train]
  def loss(c):
   r=P+c*A0
   return np.mean(np.logaddexp(0,r)-Y*r)+.03*c*c
  f=minimize_scalar(loss,method='bounded',bounds=(-10,10));assert f.success and abs(f.x)<9
  u=p.copy();u[np.flatnonzero(J)[act]]=expit(L[J][act]+v[act]*f.x);pp[k]=u
 ans[name]={'train':int(sum(tr))}
 for yr,a,b in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
  if a<cut:continue
  w=(o>=a)&(o<b);s0=w[J]
  ans[name][yr]={k:score(w,u) for k,u in pp.items()}|dict(covered=int(sum(s0)),emitted=(C[s0]>0).sum(0).tolist(),strict_raw=int(sum(s0&(F[:,0]!=F[:,1]))),sign_turns=int(sum(s0&(F[:,0]!=F[:,2]))),activated=int(sum(s0&(I0>0))),sign_straight=int(sum(s0&(F[:,0]!=F[:,3]))))
print(json.dumps(ans))
