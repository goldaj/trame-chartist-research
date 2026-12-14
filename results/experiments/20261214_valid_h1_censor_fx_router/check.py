import numpy as np,sys,json,hashlib
from pathlib import Path
from itertools import combinations
files=list(map(Path,sys.argv[1:-1]));assert len(files)==2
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
A=np.array([(maps[1][k]>p)!=b for k in ('min1','min5','min15')])
assert sum(A[1])==10482 and np.unique(A,axis=0).shape[0]==3
from datetime import datetime, date, time, timedelta, timezone
from zoneinfo import ZoneInfo
from pathlib import Path
from io import TextIOWrapper
from collections import Counter
import csv, zipfile, json, hashlib, sys
f=Path(sys.argv[-1]); sha=hashlib.sha256(f.read_bytes()).hexdigest()
assert sha=='38efbafce27f0e15df0006cc413cc02a68a18cada4f3b99e9afd42e17dd2ff2c'
EST=timezone(timedelta(hours=-5));NY=ZoneInfo('America/New_York')
start=int(datetime(2020,1,1,tzinfo=timezone.utc).timestamp());stop=int(datetime(2021,1,1,tzinfo=timezone.utc).timestamp())
clk={};minutes=set();prev=-1;excluded=0;seen={};duplicates=0;reversals=0;maxnew=-1
with zipfile.ZipFile(f) as z:
 assert z.testzip() is None
 names=[n for n in z.namelist() if n.endswith('.csv')];assert len(names)==1
 with z.open(names[0]) as r:
  for row in csv.reader(TextIOWrapper(r),delimiter=';'):
   assert len(row)==6
   t=int(datetime.strptime(row[0],'%Y%m%d %H%M%S').replace(tzinfo=EST).timestamp())
   assert t%60==0
   reversals+=int(t<prev)
   prev=t
   if t in seen:
    assert tuple(row[1:])==seen[t];duplicates+=1;continue
   assert t>maxnew
   maxnew=t;seen[t]=tuple(row[1:])
   if start<=t<stop:minutes.add(t);clk[t]=(float(row[1]),float(row[4]))
   else:excluded+=1

from scipy.special import expit
from scipy.optimize import minimize
from sklearn.metrics import roc_auc_score
t=maps[0]['t'];assert len(t)==len(orig)
H=3600;U=A.any(0)
hist=Counter(k//H for k in clk)
bank={h*H:np.log(clk[h*H+3540][1]/clk[h*H][0]) for h,n in hist.items() if n==60}
X=np.array([[bank.get(v-2*H,np.nan),bank.get(v-170*H,np.nan)] for v in orig])
assert np.isfinite(X).any()
common=np.isfinite(X).all(1);split=1593561600
tr=U&common&(t>=1577836800)&(t<split)
test=(orig>=split)&(t<1609459200);eligible=test&U&common
F=np.c_[b,abs(maps[0]['cut']-p),A.sum(0),X[:,0],abs(X[:,0]),X[:,1],abs(X[:,1])]
out={'train':int(sum(tr)),'grid':int(sum(test)),'common':int(sum(test&common)),'eligible':int(sum(eligible))}
arms={'CUT':np.zeros(len(t),bool),'oracle_with_labels':eligible&e}
yprob={}
for name,cols in [('context',[0,1,2]),('fx_signed',[0,1,2,3]),('fx_both',[0,1,2,3,4]),('lag_both',[0,1,2,5,6])]:
 f0=F[:,cols];sd=f0[tr].std(0);sd[sd==0]=1
 z=(f0-f0[tr].mean(0))/sd
 V0=np.c_[np.ones(len(t)),z];V=V0[tr];Z=e[tr]
 def loss(x):
  l=V@x
  return float(np.mean(np.logaddexp(0,l)-Z*l)+.05*x[1:]@x[1:]),V.T@(expit(l)-Z)/len(Z)+.1*np.r_[0,x[1:]]
 fit=minimize(loss,np.zeros(V.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-7
 pred=expit(V0@fit.x);arms[name]=eligible&(pred>.5);yprob[name]=float(roc_auc_score(e[eligible],pred[eligible]))
for scope,w in [('grid',test),('common',test&common)]:
 wt=np.where(y,50/sum(y&w),50/sum(~y&w))*w; b0=float(wt[~e].sum());g=np.where(e,wt,-wt)
 out[scope+'_metrics']={}
 for k,flip in arms.items():
  gain=np.where(e,1,-1)*flip;ba=b0+float(g[flip].sum())
  groups=[]; stats=[]
  for mo in np.unique(M[w]):
   q=w&(M==mo); stats.append([sum(gain[q&(y==v)]) for v in (0,1)]+[sum(q&(y==v)) for v in (0,1)])
   for v in (0,1):
    ix=np.flatnonzero(eligible&q&(b==v));n=int(sum(flip[ix]))
    if n:groups.append((ix,n))
  rg=np.random.default_rng(42);C=np.array(stats);R=C[rg.integers(len(C),size=(4096,len(C)))].sum(1)
  R=R[np.all(R[:,2:]>0,axis=1)]
  rg=np.random.default_rng(17)
  null=np.array([b0+sum(g[rg.choice(ix,n,replace=False)].sum() for ix,n in groups) for _ in range(4096)])
  out[scope+'_metrics'][k]=dict(ba=ba,auc=yprob.get(k),r=int(sum(w&flip&e)),h=int(sum(w&flip&~e)),changed_vs_context=int(sum(w&(flip!=arms['context']))),q05=float(np.quantile(50*np.sum(R[:,:2]/R[:,2:],axis=1),.05)),null_ge=float(np.mean(null>=ba-1e-10)))
print(json.dumps(out))
