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
 boundaries=np.r_[0,np.flatnonzero(np.diff(tt//3600))+1,len(tt)]
 for l,r in zip(boundaries[:-2],boundaries[2:]):
  if r-l==120 and tt[l]%7200==0 and tt[r-1]-tt[l]==7140:
   bank[int(tt[l])]=(pr[r-1,1]-pr[l,0],float(vol[l:r].sum()))
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
z=np.load(pred);t=z['t'];assert max(t)<1640995200 and np.all(np.diff(t)>0)

y,p,s=z['y'].astype(bool),z['additive'],z['prior'];B=p>s;o=t-86400;assert np.all(o%86400==0);M=o.astype('datetime64[s]').astype('datetime64[M]');L=logit(np.clip(p,1e-8,1-1e-8))
X=np.array([[bank.get(int(v)-j*3600,(np.nan,)*2) for j in range(24,4,-2)] for v in o])
J=np.isfinite(X).all((1,2)); X=X[J]

R=X[:,:,0];V=X[:,:,1]
def rank(v):return np.argsort(v,axis=1,kind='stable')
P=rank(V)
assert np.array_equal(P,rank(V*2))
def contrast(P):
 S=np.take_along_axis(R,P,axis=1)
 return np.sign(S[:,-2:].sum(1)-S[:,:2].sum(1))
F=[contrast(P),contrast(rank(np.roll(V,5,axis=1))),contrast(rank(abs(R))),np.sign(R.sum(1))]
SV=np.take_along_axis(V,P,axis=1)
SR=np.take_along_axis(R,P,axis=1)
opposed=SR[:,-2:].sum(1)*SR[:,:2].sum(1)<0
ties=(SV[:,1]==SV[:,2])|(SV[:,-2]==SV[:,-3])
tr=(o[J]>=1483228800)&(t[J]<1577836800)
assert sum(tr)>360
def score(w,u):
 q=u>s;f=(q!=B)&(q==y);h=(q!=B)&(q!=y)
 Z=np.array([[int(sum(v&f&(y==c)))-int(sum(v&h&(y==c))) for c in (0,1)]+[sum(v&(y==c)) for c in (0,1)] for k in np.unique(M[w]) for v in [w&(M==k)]])
 rng=np.random.default_rng(42); R=Z[rng.integers(0,len(Z),(4096,len(Z)))].sum(1);ok=np.all(R[:,2:]>0,axis=1)
 return dict(ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),r=int(sum(w&f)),h=int(sum(w&h)),n=int(sum(w)),q05=float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),.05)),brier=float(np.square(u[w]-y[w]).mean()))




res={'train':int(sum(tr))}
for yr,lo,hi in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
 w=(o>=lo)&(o<hi);after=w[J]
 out={'TWIN':score(w,p),'covered':int(sum(after)),'opposed':int(sum(after&opposed)),'tied_border':int(sum(after&ties)),
      'volume_diff_rotated':int(sum(after&(F[0]!=F[1]))),'volume_diff_amplitude':int(sum(after&(F[0]!=F[2])))}
 for label,x in zip(('volume','rotated','amplitude','net'),F):
  q=(x-x[tr].mean())/(x[tr].std() or 1)
  a=L[J][tr];y0=y[J][tr]
  def loss(c):
   z0=a+c*q[tr];return float(np.mean(np.logaddexp(0,z0)-y0*z0)+.03*c*c)
  fit=minimize_scalar(loss,method='bounded',bounds=(-10,10));assert fit.success and abs(fit.x)<9
  u=p.copy();u[np.flatnonzero(J)[after]]=expit(L[J][after]+q[after]*fit.x)
  out[label]=score(w,u)
 res[str(yr)]=out
print(json.dumps(res))
