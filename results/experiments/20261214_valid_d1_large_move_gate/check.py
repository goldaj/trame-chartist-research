import numpy as np,sys,json,hashlib,pandas as pd
from pathlib import Path
from itertools import combinations
files=list(map(Path,sys.argv[1:-1]));assert len(files)==4
hs=['2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383','204059377f0098d2b4985c343d3b355bdb49cef80da10abdd686c03f2cbbcbdb','930154dc45fc5e766e052c52cb07b47296d4b702d159d5968f427867d5ef8ccd','b8f61f41e02140fbbf84c83196fa23f2ed7a30ae898dd88f22dbaaa7d7d368ac']
for f,h in zip(files,hs):assert hashlib.sha256(f.read_bytes()).hexdigest()==h
maps=list(map(np.load,files))
t=maps[0]['t'];assert len(t)==1826 and max(t)<1640995200 and np.all(np.diff(t)>0)
y=maps[0]['y'].astype(bool);p=maps[0]['prior'];b=maps[0]['additive']>p
W=[]
for a,k,bk,n in zip(maps[1:],('oilsync','cross','cross'),('additive','base','base'),(75,285,9)):
 assert np.array_equal(a['t'],t) and np.array_equal(a['prior'],p) and np.array_equal(a['y'],y) and np.array_equal(a[bk]>p,b)
 v=(a[k]>p)!=b;assert v.sum()==n,(k,v.sum(),n);W.append(v)
A=np.stack(W); assert np.unique(A,axis=0).shape[0]==3
e=b!=y
orig=t-86400; M=orig.astype('datetime64[s]').astype('datetime64[M]'); Y=t.astype('datetime64[s]').astype('datetime64[Y]')

hashes=['4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e','5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822','0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c','cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532','3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70']

from scipy.special import expit
from scipy.optimize import minimize
from sklearn.metrics import roc_auc_score
D=86400;base=Path(sys.argv[-1]); C={};F={}
for yr,h0 in zip(range(2017,2022),hashes):
 f=base/f'BTCUSD_bitstamp_1min_{yr}.csv.gz';assert hashlib.sha256(f.read_bytes()).hexdigest()==h0
 x=pd.read_csv(f,usecols=['datetime_utc','open','close','volume']);d=pd.to_datetime(x.datetime_utc,utc=True)
 tt=d.to_numpy(dtype='datetime64[s]').astype('int64');assert np.all(np.diff(tt)>0) and np.all(tt%60==0) and max(tt)<1640995200
 pr=np.log(x[['open','close']].to_numpy());vol=x['volume'].to_numpy()
 assert np.isfinite(pr).all() and np.isfinite(vol).all() and min(vol)>=0
 boundary=np.r_[0,np.flatnonzero(np.diff(tt//D))+1,len(tt)]
 for l,r in zip(boundary[:-1],boundary[1:]):
  t0=int(tt[l]//D*D);ti=t0+D
  if r-l>=5 and np.array_equal(tt[r-5:r],np.arange(ti-300,ti,60)) and ti<1640995200:
   C[ti]=pr[r-1,1]
  if r-l==1440 and tt[l]==t0 and tt[r-1]==ti-60:
   vs=vol[l:r].sum()
   if vs>0:F[t0]=[pr[r-1,1]-pr[l,0],vs]
X=np.full((len(t),5),np.nan)
large=np.zeros(len(t),bool)
for j,o0 in enumerate(orig):
 days=np.arange(o0-31*D,o0-D,D);assert len(days)==30 and max(days)+D<=o0-D
 if not (o0 in C and t[j] in C and all(k in F for k in days)):continue
 m=np.array([F[k] for k in days]);r0=m[:,0];v=m[:,1];s7=r0[-7:].std();s30=r0.std()
 if s30==0:continue
 X[j]=[abs(r0[-1]),s7,s30,s7/s30,np.log(v[-1]/np.median(v))]
 large[j]=abs(C[t[j]]-C[o0])>=np.log(1.01)
valid=np.isfinite(X).all(1); tr=(t<1577836800)&valid
sd=X[tr].std(0);assert np.all(sd>0)
reg=(X-X[tr].mean(0))/sd
A0=np.c_[np.ones(len(t)),reg];V=A0[tr];Z=large[tr]
def loss(x):
 l=V@x
 return float(np.mean(np.logaddexp(0,l)-Z*l)+.05*x[1:]@x[1:]),V.T@(expit(l)-Z)/len(Z)+.1*np.r_[0,x[1:]]
fit=minimize(loss,np.zeros(V.shape[1]),method='BFGS',jac=True,tol=1e-8)
assert fit.success or np.linalg.norm(fit.jac)<1e-7
prob=expit(A0@fit.x);ref=X[:,1];u=A.any(0)
out={'train':int(sum(tr))}
for yr in (2020,2021):
 w=valid&(Y==np.datetime64(str(yr),'Y'))
 stats={'n':int(sum(w)),'large_rate':float(large[w].mean()),'brier':float(np.square(prob[w]-large[w]).mean()),
   'constant_brier':float(np.square(large[tr].mean()-large[w]).mean()),
   'eligible':int(sum(w&u)),'eligible_correctable':int(sum(w&u&e)),'arms':{}}
 for k,sc in [('std7',ref),('ridge',prob),('actual_oracle',large)]:
  f=(sc>np.quantile(sc[tr],.75))&w if k!='actual_oracle' else (w&large)
  cells=f&u; rep=sum(cells&e); h=sum(cells&~e); totalr=sum(w&u&e)
  stats['arms'][k]={'selected':int(sum(f)), 'real_large_fraction':float(large[f].mean()),
   'auc':float(roc_auc_score(large[w],sc[w])) if k!='actual_oracle' else None,
   'disputes':int(sum(cells)),'candidate_repairs':int(rep),'candidate_harms':int(h),
   'repair_capture':float(rep/totalr),'dispute_coverage':float(sum(cells)/sum(w&u))}
 out[yr]=stats
print(json.dumps(out))
