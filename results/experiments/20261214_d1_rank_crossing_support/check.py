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

o=t-86400;assert np.all(o%86400==0)
X=np.array([[bank.get(int(v)-j*3600,np.nan) for j in range(32,8,-2)] for v in o])
J=np.isfinite(X).all(1); X=X[J]
letters=[(1,1,0,1),(1,-1,0,1),(1,0,-1,1),(1,0,1,1)]
U=(1,0,0,1)
def mul(K,L):
 a,b,c,d=K;e,f,g,h=L;return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def matrix(w):
 m=U
 for i in w:m=mul(m,letters[i])
 return m
def sign(m):return int(np.sign(m[0]-m[3]))
def rank(w,i):
 vv=(w[i],np.mean(w[i-1:i+1]),np.mean(w[i-3:i+1]))
 return None if len(set(vv))!=3 else tuple(np.argsort(vv))
def parse(w):
 start=rank(w,3)
 if start is None:return (0,0,0,0,'tie')
 prev=start;word=[]
 for i in range(4,len(w)):
  nxt=rank(w,i)
  if nxt is None:return (0,0,0,len(word),'tie')
  if nxt==prev:continue
  possible=[k for k in (0,1) if nxt==tuple(prev[j] for j in ([1,0,2] if k==0 else [0,2,1]))]
  if not possible:return (0,0,0,len(word),'multiple')
  if w[i-1]==0:return (0,0,0,len(word),'unknown_sign')
  word.append(2*possible[0]+int(w[i-1]<0));prev=nxt
  if len(word)>=4 and nxt==start:
   R=matrix(word);S=matrix(sorted(word))
   return (i+1,sign(R),sign(S),len(word),'close')
 return (0,0,0,len(word),'open')
Y=o[J].astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
M=o[J].astype('datetime64[s]').astype('datetime64[M]')
from collections import Counter
Z=[parse(w) for w in X];res={}
for yr in range(2017,2022):
 ix=np.flatnonzero(Y==yr)
 a=[Z[i] for i in ix];done=[i for i in ix if Z[i][4]=='close']
 res[yr]={'n':len(a),'outcomes':dict(Counter(v[4] for v in a)), 'emits_nonzero':sum(v[1]!=0 for v in a),
  'diff':sum(v[1]!=v[2] for v in a),'opposite':sum(v[1]*v[2]<0 for v in a),
  'months_with_close':len(set(M[done])),'closes_before_latest':sum(Z[i][0]<12 for i in done)}
print(json.dumps(res))
