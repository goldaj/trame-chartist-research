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

pat=A[0].astype(int)+2*A[1].astype(int)+4*A[2].astype(int)
u=pat>0
TRAIN=t<1577836800
names={i:str(i) for i in range(1,8)}
p0=y[TRAIN].mean();weights=np.where(y,1/p0,1/(1-p0))
# Each context can choose its own cut if and only if a TRAIN-only prompt admits it.
safe={}
for q in range(1,8):
 for sign in (0,1):
  x=TRAIN&(pat==q)&(b==sign);mass=weights[x].sum()
  if sum(x)>=128:
   # No threshold search; preserve a 5 pp margin over equal gain/loss on this weighted TRAIN.
   safe[q,sign]=bool(float(weights[x&e].sum())/mass>=.55)
f=u&np.array([safe.get((q,int(v)),False) for q,v in zip(pat,b)])
out={'accepted':[list(q) for q,h in safe.items() if h],'fitted_cells':len(safe),'years':{}}
for yr in (2020,2021):
 w=Y==np.datetime64(str(yr),'Y')
 wt=w*np.where(y,50/sum(w&y),50/sum(w&~y));g=np.where(e,wt,-wt);base=float(wt[~e].sum())
 out['years'][yr]={'n':int(sum(w)),'base':base,'oracle':base+float(wt[u&e].sum()),'cells':{},'router':{}}
 for q in range(1,8):
  x=w&(pat==q)
  out['years'][yr]['cells'][q]={'n':int(sum(x)),'repairs':int(sum(x&e)),'harm':int(sum(x&~e)),'oracle_gain':float(wt[x&e].sum()),'flip_gain':float(g[x].sum())}
 r=out['years'][yr]['router'];r['repairs']=int(sum(w&f&e));r['harm']=int(sum(w&f&~e));r['ba']=base+float(g[f].sum())
 C=[];groups=[]
 for mo in np.unique(M[w]):
  q=w&(M==mo);C.append([sum(q&f&e&(y==v))-sum(q&f&~e&(y==v)) for v in (0,1)]+[sum(q&(y==v)) for v in (0,1)])
  for sign in (0,1):
   ix=np.flatnonzero(q&u&(b==sign));n=int(sum(f[ix]))
   if n:groups.append((ix,n))
 C=np.array(C);rg=np.random.default_rng(42);R=C[rg.integers(len(C),size=(2048,len(C)))].sum(1);R=R[np.all(R[:,2:]>0,axis=1)]
 r['q05']=float(np.quantile(50*np.sum(R[:,:2]/R[:,2:],axis=1),.05))
 rg=np.random.default_rng(17);null=np.full(2048,base)
 for ix,n in groups:
  null+=np.array([g[rg.choice(ix,n,replace=False)].sum() for _ in range(len(null))])
 r['null_ge']=float(np.mean(null>=r['ba']-1e-10))
print(json.dumps(out))
