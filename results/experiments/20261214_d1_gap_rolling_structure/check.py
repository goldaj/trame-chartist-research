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
o=t-86400;assert np.all(o%86400==0)
X=np.array([[bank.get(int(v)-j*3600,np.nan) for j in range(192,6,-3)] for v in o])
J=np.isfinite(X).all(1); X=X[J]; o=o[J];t=t[J]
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
 return (term,sg if done else 0,ft,bt),(done,done,first,back),init
assert process([-2,1,-3,-3,-3,-3])==((1,-1,1,0),(2,2,2,0),1)
assert process([1,-2,-3,-3,-3,-3])[1][0]==0
A=abs(X);E=A[:,-6:];S=np.sign(X[:,-6:]).astype(int);H=A[:,:-6]
assert H.shape[1]==56 and E.shape[1]==6
tr=t<1577836800;U=E[tr];th=np.quantile(U[U>0],[1/3,2/3])
out={}
for n in (0,8,56):
 K=np.digitize(E,th)+1
 if n:
  K=np.zeros(E.shape,int)
  for j in range(6):
   hist=A[:,56+j-n:56+j]
   assert hist.shape[1]==n
   V=np.nanquantile(np.where(hist>0,hist,np.nan),[1/3,2/3],axis=1).T
   K[:,j]=1+(E[:,j]>V[:,0]).astype(int)+(E[:,j]>V[:,1]).astype(int)
 parsed=[process(w) for w in (S*K).tolist()]
 F=np.array([v[0][0] for v in parsed]);C=np.array([v[1][0] for v in parsed]);I0=np.array([v[2] for v in parsed])
 if n==0:F0,C0=F.copy(),C.copy()
 h=np.median(H,axis=1);short=np.median(H[:,-4:],axis=1)
 ratio=np.divide(short,h,out=np.full(len(h),np.nan),where=h>0)
 out[n]={}
 for yr,a,b in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
  w=(o>=a)&(o<b);out[n][yr]={}
  for label,r in [('all',np.ones(len(o),bool)),('up',ratio>1.5),('down',ratio<2/3),('stable',(ratio>=2/3)&(ratio<=1.5))]:
   q=w&r
   out[n][yr][label]=dict(n=int(sum(q)),activated=int(sum(q&(I0>0))),emitted=int(sum(q&(C>0))),both_nonzero=int(sum(q&(C>0)&(C0>0))),exact_front=int(sum(q&(C==C0)&(C>0))),same_token=int(sum(q&(C==C0)&(F==F0)&(C>0))),any_emit=int(sum(q&((C>0)|(C0>0)))))
print(json.dumps(out))
