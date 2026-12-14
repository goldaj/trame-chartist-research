import numpy as np,sys,json,hashlib
from pathlib import Path
from itertools import combinations
files=list(map(Path,sys.argv[1:]));assert len(files)==5
hs=['ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546','a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01','31e54645dc1d76dd16b189387b4db461b3790d746b707fbda54609f0a1d442d4','cb0e919aa437c22e5ebc2812f9a9a753e9882a4f8d5d13b0ba5c9ce558759640','a00f46003d815f2ea2ada55216d2ea234df9976bb912cf18cdb36f90612ec212']
for f,h in zip(files,hs):assert hashlib.sha256(f.read_bytes()).hexdigest()==h
maps=list(map(np.load,files))
t=maps[0]['t'];assert len(t)==43800 and max(t)<1640995200 and np.all(np.diff(t)>0)
y=maps[0]['y'].astype(bool);p=maps[0]['prior'];b=maps[0]['cut']>p
W=[]
for a,k,bk,n in zip(maps[1:],('min5','diedre','crosscut','quotetriad'),('cut','ridge','ridge','additive'),(10482,None,2252,125)):
 assert np.array_equal(a['t'],t) and np.array_equal(a['prior'],p) and np.array_equal(a['y'],y) and np.array_equal(a[bk]>p,b)
 v=(a[k]>p)!=b;assert n is None or v.sum()==n,(k,v.sum(),n);W.append(v)
A=np.stack(W); assert np.unique(A,axis=0).shape[0]==4
e=b!=y
orig=t-3600; M=orig.astype('datetime64[s]').astype('datetime64[M]'); Y=t.astype('datetime64[s]').astype('datetime64[Y]')
import math
rng=np.random.default_rng(42);u=A.any(0);res={}
for lbl,w in [('total',np.ones(len(t),bool))]+[(str(k),Y==k) for k in np.unique(Y)]:
 wt=np.where(y,50/sum(w&y),50/sum(w&~y))*w
 base=wt[~e].sum();gg=np.where(e,wt,-wt);v=A.sum(0)>=3
 orc=base+wt[u&e].sum();null=np.full(4096,base)
 for mo in np.unique(M[w]):
  for d in (0,1):
   ix=np.flatnonzero(w&(M==mo)&(b==d))
   if not len(ix):continue
   zz=u[ix];h0=wt[ix]*e[ix]
   g=np.array([h0@np.roll(zz,i) for i in range(len(ix))])
   null+=g[rng.integers(len(g),size=4096)]
 res[lbl]=dict(n=int(w.sum()),base=base,oracle=orc,oracle_null_median=float(np.median(null)),oracle_null_ge=float(np.mean(null>=orc-1e-10)),oracle_without_censor=base+wt[A[1:].any(0)&e].sum(),solo=[float(base+wt[z&e].sum()) for z in A],major=base+gg[v].sum(),any=base+gg[u].sum(),union=int(sum(w&u)),major_n=int(sum(w&v)),unique_flips=[int(sum(w&z&(A.sum(0)==1))) for z in A],exclusive_repairs=[int(sum(w&e&z&(A.sum(0)==1))) for z in A])
print(json.dumps(res))
