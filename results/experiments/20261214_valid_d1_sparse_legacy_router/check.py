import numpy as np,sys,json,hashlib
from pathlib import Path
from itertools import combinations
files=list(map(Path,sys.argv[1:]));assert len(files)==4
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
u=A.any(0);train=t<1577836800; margin=abs(maps[0]['additive']-p);hi=margin>np.median(margin[train&u])
k=(A.T@(1<<np.arange(3))).astype(int); count=A.sum(0)
fitwt=np.where(y,.5/sum(train&y),.5/sum(train&~y))
res={}
for arm,key in [('count',count),('mask',k),('context',4*k+2*b+hi),('major',count)]:
 ready=np.zeros(len(t),bool);flip=np.zeros(len(t),bool);admitted=0
 if arm=='major':ready=u;flip=count>=2
 else:
  for v in np.unique(key):
   ix=(key==v)&u;f=ix&train
   if sum(f)<8:continue
   ready|=ix
   if fitwt[f&e].sum()>fitwt[f&~e].sum():flip|=ix;admitted+=1
 res[arm]={'admitted':admitted}
 for year in ('2020','2021'):
  w=Y==np.datetime64(year,'Y');wt=np.where(y,50/sum(w&y),50/sum(w&~y))*w
  b0=wt[~e].sum();gg=np.where(e,wt,-wt);val=b0+gg[flip].sum();rng=np.random.default_rng(42);null=np.full(4096,b0)
  for m in np.unique(M[w]):
   for d in (0,1):
    ix=np.flatnonzero(w&(M==m)&(b==d)&u)
    if not len(ix):continue
    cost=np.asarray([gg[ix]@np.roll(flip[ix],i) for i in range(len(ix))])
    null+=cost[rng.integers(len(cost),size=len(null))]
  res[arm][year]=dict(n=int(w.sum()),eligible=int(sum(w&u)),ready=int(sum(w&ready)),ba=val,base=b0,r=int(sum(w&flip&e)),h=int(sum(w&flip&~e)),null_median=float(np.median(null)),null_ge=float(np.mean(null>=val-1e-10)))
print(json.dumps(res))
