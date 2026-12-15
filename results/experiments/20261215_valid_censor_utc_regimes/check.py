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
assert np.all(orig%3600==0)
p0=y[TRAIN].mean();weights=np.where(y,1/p0,1/(1-p0))
H=orig%86400//21600
cu=np.r_[0,np.cumsum(u)]; k=np.arange(len(u))
prev6=(k>=6)&(orig-orig[np.maximum(0,k-6)]==6*3600)
rec=(cu[k]-cu[np.maximum(0,k-6)])>=2
out={'six_missing_total':int(sum(~prev6))}
for arm,key in [('regime',H*2+b),('rank',(H*2+b)*2+rec)]:
 safe=[];fitted=0
 eligible=u&(prev6 if arm=='rank' else np.ones(len(u),dtype=bool))
 for cid in np.unique(key):
  x=TRAIN&eligible&(key==cid)
  if sum(x)<128:continue
  fitted+=1
  if weights[x&e].sum()/weights[x].sum()>=.55:safe.append(int(cid))
 f=eligible&np.isin(key,safe);r={'fitted':fitted,'admitted':safe,'years':{}}
 for yr in (2020,2021):
  w=Y==np.datetime64(str(yr),'Y')
  wt=w*np.where(y,50/sum(w&y),50/sum(w&~y));g=np.where(e,wt,-wt);base=float(wt[~e].sum())
  ba=base+float(g[f].sum())
  C=[];groups={0:[],1:[]}
  for mo in np.unique(M[w]):
   q=w&(M==mo);C.append([sum(q&f&e&(y==v))-sum(q&f&~e&(y==v)) for v in (0,1)]+[sum(q&(y==v)) for v in (0,1)])
   for sign in (0,1):
    for typ,hs in [(0,[np.ones(len(u),dtype=bool)]),(1,[H==j for j in range(4)])]:
     for cell in hs:
      ix=np.flatnonzero(q&eligible&(b==sign)&cell);n=int(sum(f[ix]))
      if n:groups[typ].append((ix,n))
  C=np.array(C);rg=np.random.default_rng(42);R=C[rg.integers(len(C),size=(2048,len(C)))].sum(1);R=R[np.all(R[:,2:]>0,axis=1)]
  pools={}
  for typ,grp in groups.items():
   rg=np.random.default_rng(17);null=np.full(2048,base)
   for ix,n in grp:
    if n==len(ix):null+=g[ix].sum()
    else:null+=np.array([g[rg.choice(ix,n,replace=False)].sum() for _ in range(len(null))])
   pools[typ]=dict(ge=float(np.mean(null>=ba-1e-10)),median=float(np.median(null)),groups=len(grp))
  r['years'][yr]=dict(n=int(sum(w)),base=base,ba=ba,repairs=int(sum(w&f&e)),harms=int(sum(w&f&~e)),q05=float(np.quantile(50*np.sum(R[:,:2]/R[:,2:],axis=1),.05)),null=pools)
 out[arm]=r
print(json.dumps(out))
