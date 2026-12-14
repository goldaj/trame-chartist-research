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
 boundaries=np.r_[0,np.flatnonzero(np.diff(tt//1800))+1,len(tt)]
 for l,r in zip(boundaries,boundaries[1:]):
  if r-l==30 and tt[l]%1800==0 and tt[r-1]-tt[l]==1740:
   bank[int(tt[l])]=pr[r-1,1]-pr[l,0]
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
z=np.load(pred);t=z['t'];assert max(t)<1640995200 and np.all(np.diff(t)>0)


from itertools import permutations,product
o=t-3600;assert np.all(o%3600==0)
X=np.array([[bank.get(int(v)-j*1800,np.nan) for j in range(14,2,-1)] for v in o])
J=np.isfinite(X).all(1); X=X[J]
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
    for s in (0,1):
     words=[tuple(2*i+s for i in w) for w in paths]
     assert len({matrix(w) for w in words})==1
     routes[(a,b,s)]=words[0]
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
from collections import Counter
Z=[]
for w in X:
 ranks=[rank(w,i) for i in range(3,12)]
 Z.append((parse(ranks,w,True),parse(ranks,w,False)))
YR=o[J].astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
M=o[J].astype('datetime64[s]').astype('datetime64[M]')
res={}
for yr in range(2017,2022):
 ix=np.flatnonzero(YR==yr);d=[Z[i] for i in ix]; ls=[(i,Z[i][1]) for i in ix if Z[i][1][0]>0]
 assert all(not a[0] or a==b for a,b in d)
 res[yr]={'n':len(d),'strict':dict(Counter(a[-1] for a,b in d)),'canon':dict(Counter(b[-1] for a,b in d)),
    'common':sum(a[0]>0 and b[0]>0 for a,b in d),'canon_nonzero':sum(v[1]!=0 for _,v in ls),
    'canon_vs_sort_opposite':sum(v[1]*v[2]<0 for _,v in ls),'canon_vs_sort_change':sum(v[1]!=v[2] for _,v in ls),
    'canon_months':len(set(M[i] for i,v in ls)),'canon_edges':sum(v[3] for _,v in ls),
    'canon_multiple_intervals':sum(v[4] for _,v in ls)}
print(json.dumps(res))
