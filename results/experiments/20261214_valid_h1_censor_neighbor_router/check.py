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

from scipy.spatial import cKDTree
from sklearn.metrics import roc_auc_score
ok=A.any(0);tr=ok&(t<1577836800)
X=np.column_stack([abs(maps[0]['cut']-p),*[abs(maps[1][k]-p) for k in ('min1','min5','min15')]])
# The target is whether switching corrects CUT; predictions are independent at every origin.
out={'train':int(sum(tr))}
arms={}
for name,cols,k,strata in [('margin',[0],64,False),('margins',[0,1,2,3],64,False),('margins_strata',[0,1,2,3],64,True),('margins_smooth',[0,1,2,3],256,True)]:
 score=np.zeros(len(t))
 for d in (0,1):
  for n in (range(1,4) if strata else [0]):
   cell=ok&(b==d)&((A.sum(0)==n) if strata else True)
   fit=cell&tr;ev=cell&~tr
   if not sum(ev):continue
   if sum(fit)<k:continue
   F=X[:,cols];mu=F[fit].mean(0);sd=F[fit].std(0);sd[sd==0]=1
   Z=(F-mu)/sd
   _,ix=cKDTree(Z[fit]).query(Z[ev],k=k,workers=1)
   # Balanced-accuracy weights use TRAIN target frequencies, never monitor class counts.
   p0=y[t<1577836800].mean();wf=np.where(y[fit],.5/p0,.5/(1-p0))[ix]
   score[ev]=(e[fit][ix]*wf).sum(1)/wf.sum(1)
 arms[name]=(ok&(score>.5),score)
for yr in (2020,2021):
 w=Y==np.datetime64(str(yr),'Y');ready=w&ok
 wt=np.where(y,50/sum(w&y),50/sum(w&~y))*w;b0=float(wt[~e].sum());g=np.where(e,wt,-wt)
 out[yr]={'n':int(sum(w)),'eligible':int(sum(ready)),'base':b0,'oracle':b0+float(g[ready&e].sum()),'arms':{}}
 for name,(flip,sc) in arms.items():
  stats=[];groups=[]
  for mo in np.unique(M[w]):
   q=w&(M==mo);stats.append([sum(q&flip&e&(y==v))-sum(q&flip&~e&(y==v)) for v in (0,1)]+[sum(q&(y==v)) for v in (0,1)])
   for d in (0,1):
    for n in (1,2,3):
     ix=np.flatnonzero(ready&q&(b==d)&(A.sum(0)==n));nn=int(sum(flip[ix]))
     if nn:groups.append((ix,nn))
  C=np.asarray(stats);rg=np.random.default_rng(42);R=C[rg.integers(len(C),size=(2048,len(C)))].sum(1);R=R[np.all(R[:,2:]>0,axis=1)]
  rg=np.random.default_rng(17);null=np.full(2048,b0)
  for ix,nn in groups:null+=np.array([g[rg.choice(ix,nn,replace=False)].sum() for _ in range(len(null))])
  ba=b0+float(g[flip].sum())
  out[yr]['arms'][name]={'ba':ba,'auc':float(roc_auc_score(e[ready],sc[ready])),
   'repair':int(sum(w&flip&e)),'harm':int(sum(w&flip&~e)),'q05_pp':float(np.quantile(50*np.sum(R[:,:2]/R[:,2:],axis=1),.05)),
   'null_ge':float(np.mean(null>=ba-1e-10))}
print(json.dumps(out))
