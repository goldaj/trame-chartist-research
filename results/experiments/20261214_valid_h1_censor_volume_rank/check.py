import numpy as np,sys,json,hashlib
from pathlib import Path
from itertools import combinations
files=list(map(Path,sys.argv[1:3]));assert len(files)==2
hs=['ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546','a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01']
for f,h in zip(files,hs):assert hashlib.sha256(f.read_bytes()).hexdigest()==h
maps=list(map(np.load,files))
t=maps[0]['t'];assert len(t)==43800 and max(t)<1640995200 and np.all(np.diff(t)>0)
y=maps[0]['y'].astype(bool);p=maps[0]['prior'];b=maps[0]['cut']>p
W=[]
for a,k,bk,n in zip(maps[1:],('min5',),('cut',),(10482,)):
 assert np.array_equal(a['t'],t) and np.array_equal(a['prior'],p) and np.array_equal(a['y'],y) and np.array_equal(a[bk]>p,b)
 v=(a[k]>p)!=b;assert n is None or v.sum()==n,(k,v.sum(),n);W.append(v)
A=np.stack(W); assert np.unique(A,axis=0).shape[0]==1
e=b!=y
orig=t-3600; M=orig.astype('datetime64[s]').astype('datetime64[M]'); Y=t.astype('datetime64[s]').astype('datetime64[Y]')
import pandas as pd
from scipy.special import expit
from scipy.optimize import minimize
B0=Path(sys.argv[3])
hs=['4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e','5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822','0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c','cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532','3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70']
S=1483228800
bank=np.full(((1640995200-S)//60,2),np.nan)
for yr,h in zip(range(2017,2022),hs):
 f=B0/f'BTCUSD_bitstamp_1min_{yr}.csv.gz';assert hashlib.sha256(f.read_bytes()).hexdigest()==h
 tab=pd.read_csv(f,usecols=['datetime_utc','open','close','volume'])
 tt=pd.to_datetime(tab.datetime_utc,utc=True).to_numpy(dtype='datetime64[s]').astype('int64')
 p0=tab.close.to_numpy();p1=tab.open.to_numpy(); vol=tab.volume.to_numpy()
 assert min(tt)>=S and max(tt)<1640995200 and np.all(tt%60==0) and np.all(np.diff(tt)>0) and np.all((p0>0)&(p1>0)) and np.all(vol>=0)
 bank[(tt-S)//60]=np.c_[np.sign(p0-p1),vol]
dt=(orig[:,None]-S)//60-np.arange(56,1,-1)
assert np.all((orig[:,None]-((dt*60+S)+60))>=60)
V=bank[np.clip(dt,0,len(bank)-1)];ok=np.all(np.isfinite(V),axis=(1,2))&np.all((dt>=0)&(dt<len(bank)),axis=1)
u=A[0]&ok
def feat(i):
 j=55 if i==2 else 50; g=V[:,j-5:j,1];d=g.sum(1);m=V[:,j-50:j-5,1].mean(1)*5
 def div(x,y):return np.divide(x,y,out=np.zeros_like(x),where=(y>0)&np.isfinite(x))
 q=np.column_stack([np.clip(div(d,m),0,10),div(g.max(1),d),div((g*V[:,j-5:j,0]).sum(1),d),(g>0).mean(1)])
 return q
tr=u&(t<1577836800);tr_all=t<1577836800
w0=np.where(y,.5/sum(tr_all&y),.5/sum(tr_all&~y));wfit=w0[tr]/w0[tr].mean();target=e[tr]
def fit(X):
 if X.shape[1]:
  avg=X[tr].mean(0);sd=X[tr].std(0);sd[sd==0]=1;X=(X-avg)/sd
 Z=np.c_[np.ones(len(t)),X]; V=Z[tr]
 def fn(c):
  l=V@c;C=c.copy();C[0]=0
  return np.mean(wfit*(np.logaddexp(0,l)-target*l))+.03*(C@C),V.T@(wfit*(expit(l)-target))/len(l)+.06*C
 f=minimize(fn,np.zeros(Z.shape[1]),method='BFGS',jac=True,tol=1e-8);assert f.success or np.linalg.norm(f.jac)<1e-6
 return Z@f.x
from scipy.stats import rankdata
res={}
for k,U in [('recent',feat(2)),('earlier',feat(1))]:
 v=fit(U);q90=np.quantile(v[tr],.9)
 res[k]={}
 for yr in ('2020','2021'):
  w=Y==np.datetime64(yr,'Y')
  ix=np.flatnonzero(w&u);sort=ix[np.argsort(-v[ix],kind='stable')]
  P=e[ix]; rr=rankdata(v[ix]);num=P.sum()
  au=(rr[P].sum()-num*(num+1)/2)/(num*(len(ix)-num))
  wt=np.where(y,50/sum(w&y),50/sum(w&~y))*w; gg=np.where(e,wt,-wt);base=wt[~e].sum()
  arms={'train_p90':ix[v[ix]>q90],'top10':sort[:int(len(ix)*.1)],'top25':sort[:int(len(ix)*.25)]}
  res[k][yr]={'auroc':au,'base':base,'eligible':len(ix)}
  for arm,idx in arms.items():
   f=np.zeros(len(t),bool);f[idx]=True;g=np.random.default_rng(42);n=np.full(4096,base)
   for mo in np.unique(M[w]):
    for d in (0,1):
     isel=np.flatnonzero(w&(M==mo)&(b==d)&u)
     if len(isel):
      a=f[isel];h=gg[isel];xs=np.array([h@np.roll(a,j) for j in range(len(isel))])
      n+=xs[g.integers(len(xs),size=len(n))]
   val=base+gg[f].sum()
   res[k][yr][arm]=dict(ba=val,r=int(sum(f&e)),h=int(sum(f&~e)),null_median=float(np.median(n)),ge=float(np.mean(n>=val-1e-10)))
print(json.dumps(res))
