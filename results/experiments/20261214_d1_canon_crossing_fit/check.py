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
X=np.array([[bank.get(int(v)-j*3600,np.nan) for j in range(32,8,-2)] for v in o])
J=np.isfinite(X).all(1); X=X[J];M=o.astype('datetime64[s]').astype('datetime64[M]');L=logit(np.clip(p,1e-8,1-1e-8))

from itertools import permutations,product
letters=[(1,1,0,1),(1,-1,0,1),(1,0,-1,1),(1,0,1,1)]
U=(1,0,0,1)
def mul(K,L):
 a,b,c,d=K;e,f,g,h=L;return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def matrix(w):
 m=U
 for i in w:m=mul(m,letters[i])
 assert m[0]*m[3]-m[1]*m[2]==1
 return m
def sign(m):return int(np.sign(m[0]-m[3]))
def swap(r,i):
 r=list(r);r[i],r[i+1]=r[i+1],r[i];return tuple(r)
def run(r,word):
 for k in word:r=swap(r,k)
 return r
routes={}
for a in permutations(range(3)):
 for b in permutations(range(3)):
  for k in range(4):
   paths=[w for w in product((0,1),repeat=k) if run(a,w)==b]
   if paths:
    for sg in (0,1):
     words=[tuple(2*i+sg for i in w) for w in paths]
     assert len({matrix(w) for w in words})==1
     routes[(a,b,sg)]=words[0]
    break
assert len(routes)==72
def rank(w,i):
 v=(w[i],np.mean(w[i-1:i+1]),np.mean(w[i-3:i+1]))
 return None if len(set(v))!=3 else tuple(np.argsort(v))
def parse(rankings,w,strict):
 initial=rankings[0];prev=initial;word=[];cnt=0;multi=0
 if initial is None:return (0,0,0,0,0,'tie')
 for i,nxt in enumerate(rankings[1:],4):
  if nxt is None:return (0,0,0,0,multi,'tie')
  if nxt==prev:continue
  if w[i-1]==0:return (0,0,0,0,multi,'zero')
  leg=routes[(prev,nxt,int(w[i-1]<0))]
  if len(leg)>1:
   multi+=1
   if strict:return (0,0,0,0,multi,'multi')
  word.extend(leg);prev=nxt;cnt+=1
  if cnt>=4 and nxt==initial:
   return (i+1,sign(matrix(word)),sign(matrix(sorted(word))),len(word),multi,'close')
 return (0,0,0,0,multi,'open')

Z=[]
for w in X:
 ranks=[rank(w,i) for i in range(3,12)]
 S=parse(ranks,w,True);K=parse(ranks,w,False)
 assert not S[0] or S==K
 Z.append([int(K[0]>0),int(S[0]>0),K[1],K[2],int(np.sign(w[K[0]-2])) if K[0] else 0])
D=np.array(Z)
def score(w,u):
 q=u>s;f=(q!=B)&(q==y);h=(q!=B)&(q!=y)
 Z=np.array([[int(sum(v&f&(y==c)))-int(sum(v&h&(y==c))) for c in (0,1)]+[sum(v&(y==c)) for c in (0,1)] for k in np.unique(M[w]) for v in [w&(M==k)]])
 rng=np.random.default_rng(42); R=Z[rng.integers(0,len(Z),(4096,len(Z)))].sum(1);ok=np.all(R[:,2:]>0,axis=1)
 return dict(ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),r=int(sum(w&f)),h=int(sum(w&h)),n=int(sum(w)),q05=float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),.05)),brier=float(np.square(u[w]-y[w]).mean()))


res={}
for name,lo,cut in [('long',1483228800,1577836800),('near',1577836800,1609459200)]:
 train=(t[J]<cut)&(o[J]>=lo)&(D[:,0]>0);after=(o[J]>=cut)&(D[:,0]>0)
 arms={'TWIN':p}
 for j,k in [(2,'matrix'),(3,'sorted'),(4,'last')]:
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
  res[name][yr]={k:score(w,u) for k,u in arms.items()} | dict(covered=int(sum(s0)),canon_n=int(sum(D[s0,0])),strict_n=int(sum(D[s0,1])),
     sign_nonzero=int(sum(D[s0,2]!=0)),opposed_sorted=int(sum(D[s0,2]*D[s0,3]<0)))
assert abs(res['long'][2020]['TWIN']['ba']-.566956628277383)<1e-10
assert abs(res['long'][2021]['TWIN']['ba']-.5583846804397729)<1e-10
print(json.dumps(res))
