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
 x=pd.read_csv(f,usecols=['datetime_utc','open','close','volume','high','low']);d=pd.to_datetime(x.datetime_utc,utc=True)
 tt=d.to_numpy(dtype='datetime64[s]').astype('int64');assert np.all(np.diff(tt)>0) and np.all(tt%60==0) and max(tt)<1640995200
 pr=np.log(x[['open','close','high','low']].to_numpy());vol=x['volume'].to_numpy();assert np.isfinite(pr).all() and np.isfinite(vol).all() and min(vol)>=0
 boundaries=np.r_[0,np.flatnonzero(np.diff(tt//3600))+1,len(tt)]
 for l,r in zip(boundaries[:-2],boundaries[2:]):
  if r-l==120 and tt[l]%7200==0 and tt[r-1]-tt[l]==7140:
   bank[int(tt[l])]=(pr[r-1,1],(pr[l:r,2].max()+pr[l:r,3].min())*.5)
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
z=np.load(pred);t=z['t'];assert max(t)<1640995200 and np.all(np.diff(t)>0)
o=t-86400;assert np.all(o%86400==0)
X=np.array([[bank.get(int(v)-j*3600,(np.nan,np.nan)) for j in range(24,8,-2)] for v in o])
J=np.isfinite(X).all((1,2)); X=X[J]; O=o[J]


def parse(w):
 prev=0
 for i in range(1,len(w)):
  close,mid=w[i]-w[i-1]
  q=int(np.sign(close)) if close*mid<0 else 0
  if q and q==prev:
   a,b=w[i]-w[i-2]; den=abs(a)+abs(b)
   return i+1,q,float((abs(a)-abs(b))/den)*q, float(abs(a)),float(abs(b))
  prev=q
 return 0,0,0.,0.,0.
f=np.array([[0.,2.],[1.,1.],[2.,0.],[8.,8.]])
assert parse(f)==(3,1,0.,2.,2.) and parse(f[:2])[0]==0
D=np.array([parse(w) for w in X])
for w,z in zip(X,D):
 if z[0]:assert np.array_equal(z,parse(w[:int(z[0])]))


from itertools import product
def first(p):
 a=parse(p);return (int(a[0]),int(a[1]))
grid=(-1,0,1)
def joint(w,eps):
 S={(j,0,0,0) for j in grid}
 for i in range(1,len(w)):
  n=set();dc=float(w[i,0]-w[i-1,0]);sgn=int(np.sign(dc))
  for j,q,k,label in S:
   if k:
    n.add((0,0,k,label));continue
   for z in grid:
    dm=(w[i,1]+z*eps)-(w[i-1,1]+j*eps)
    r=sgn if dc*dm<0 else 0
    n.add((0,0,i+1,r) if r and r==q else (z,r,0,0))
  S=n
 return {(k,l) for _,_,k,l in S}
for fixture in (f,np.array([[0,.001],[1,0.],[0,.001],[1,0.],[2,-.001]])):
 for eps in (.0001,.001,.1):
  for k in range(1,len(fixture)+1):
   w=fixture[:k]; slow=set()
   for g in product(grid,repeat=k):
    p=w.copy();p[:,1]+=np.array(g)*eps;slow.add(first(p))
   assert joint(w,eps)==slow
res={}
for yr,lo,hi in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
 use=(O>=lo)&(O<hi)
 res[yr]={"n":int(sum(use)),"emits":int(sum(D[use,0]>0)),"probes":{}}
 for e in (1,5,10):
  eps=e/10000.; c=dict(single_certain=0,joint_certain=0,missed_possible_by_single=0,joint_possible_not_nominal=0,joint_forced_ambiguous=0)
  for w,d in zip(X[use],D[use]):
   base=int(d[0]),int(d[1]); single={base}
   for i in range(len(w)):
    for sign in (-1,1):
     p=w.copy();p[i,1]+=sign*eps;single.add(first(p))
   z=joint(w,eps)
   assert single<=z
   c['single_certain']+=int(len(single)==1 and (0,0) not in single)
   c['joint_certain']+=int(len(z)==1 and (0,0) not in z)
   c['missed_possible_by_single']+=int(single=={(0,0)} and z!=single)
   c['joint_possible_not_nominal']+=int(base==(0,0) and len(z)>1)
   c['joint_forced_ambiguous']+=int(len(z)>1 and (0,0) not in z)
  res[yr]['probes'][e]=c
print(json.dumps(res))
