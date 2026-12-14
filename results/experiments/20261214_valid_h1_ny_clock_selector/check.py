import numpy as np,sys,json,hashlib,pandas as pd
from pathlib import Path
from itertools import combinations
files=list(map(Path,sys.argv[1:]));assert len(files)==2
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

from scipy.special import expit
from scipy.optimize import minimize
from sklearn.metrics import roc_auc_score
from datetime import datetime,timezone
from zoneinfo import ZoneInfo
from collections import Counter
NY=ZoneInfo('America/New_York')
def local(v):
 z=datetime.fromtimestamp(int(v),timezone.utc);n=z.astimezone(NY)
 return (z.weekday()<5,n.weekday()<5,z.hour,n.hour,int(n.utcoffset().total_seconds()//3600))
C=np.array([local(v) for v in orig])
assert local(1590969600)[-1]==-4 and local(1606780800)[-1]==-5
utc=C[:,0].astype(bool);ny=C[:,1].astype(bool)
N=ny&((C[:,3]==15)|(C[:,3]==16));U=utc&((C[:,2]==20)|(C[:,2]==21));V=ny&((C[:,3]==12)|(C[:,3]==13))
u=A.any(0);F=np.c_[b,abs(maps[0]['cut']-p),A.sum(0),N,U,V,ny]
clock={}
for yr in (2020,2021):
 w=Y==np.datetime64(str(yr),'Y')
 clock[yr]=dict(active_NY=int(sum(w&N)),active_UTC=int(sum(w&U)),diff=int(sum(w&(N^U))),disagreement_diff=int(sum(w&u&(N^U))),fake_ny_midday=int(sum(w&V)))
valid=np.isfinite(F).all(1); ready=valid&u; tr=ready&(t<1577836800)
out={'train':int(sum(tr)),'clock':clock}
arms={}
for k,cols in [('context',[0,1,2,6]),('local',[0,1,2,6,3]),('fixed_utc',[0,1,2,6,4]),('local_midday',[0,1,2,6,5])]:
 f0=F[:,cols];sd=f0[tr].std(0);sd[sd==0]=1
 z=(f0-f0[tr].mean(0))/sd
 W=np.c_[np.ones(len(t)),z];V=W[tr];Z=e[tr]
 def loss(x):
  l=V@x
  return float(np.mean(np.logaddexp(0,l)-Z*l)+.05*x[1:]@x[1:]),V.T@(expit(l)-Z)/len(Z)+.1*np.r_[0,x[1:]]
 fit=minimize(loss,np.zeros(V.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-7
 pred=expit(W@fit.x);arms[k]=(ready&(pred>.5),pred)
for yr in (2020,2021):
 w=Y==np.datetime64(str(yr),'Y');ok=w&ready
 wt=np.where(y,50/sum(w&y),50/sum(w&~y))*w;b0=float(wt[~e].sum());g=np.where(e,wt,-wt)
 out[yr]={'n':int(sum(w)),'ready':int(sum(ok)),'common_hours':int(sum(valid&w)),
  'base':b0,'oracle':b0+float(g[ok&e].sum()),'arms':{}}
 for k,(flip,sc) in arms.items():
  groups=[]; stats=[]
  for mo in np.unique(M[w]):
   q=w&(M==mo);stats.append([sum(q&flip&e&(y==v))-sum(q&flip&~e&(y==v)) for v in (0,1)]+[sum(q&(y==v)) for v in (0,1)])
   for d in (0,1):
    ix=np.flatnonzero(ok&q&(b==d));nn=int(sum(flip[ix]))
    if nn:groups.append((ix,nn))
  rg=np.random.default_rng(42);C=np.array(stats);R=C[rg.integers(len(C),size=(4096,len(C)))].sum(1);R=R[np.all(R[:,2:]>0,axis=1)]
  rg=np.random.default_rng(17);null=np.full(4096,b0)
  for ix,nn in groups:null+=np.array([g[rg.choice(ix,nn,replace=False)].sum() for _ in range(len(null))])
  ba=b0+float(g[flip].sum())
  out[yr]['arms'][k]={'BA':ba,'auc':float(roc_auc_score(e[ok],sc[ok])),
  'Brier_repair':float(np.square(sc[ok]-e[ok]).mean()),'changed_vs_context':int(sum(w&(flip!=arms['context'][0]))),
  'repair':int(sum(w&flip&e)),'harm':int(sum(w&flip&~e)),'q05_pp':float(np.quantile(50*np.sum(R[:,:2]/R[:,2:],axis=1),.05)),
  'null_ge':float(np.mean(null>=ba-1e-10))}
print(json.dumps(out))
