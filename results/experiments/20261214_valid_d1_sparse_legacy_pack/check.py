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
rng=np.random.default_rng(42);u=A.any(0)
out={}
for lbl,w in [('total',np.ones(len(t),bool))]+[(str(k),Y==k) for k in np.unique(Y)]:
 wt=np.where(y,50/sum(w&y),50/sum(w&~y))*w
 base=wt[~e].sum()
 r=lambda v:float(wt[v&e].sum())
 h=lambda v:float(wt[v&~e].sum())
 group=[]
 for m in np.unique(M[w]):
  for v in (0,1):
   ix=np.flatnonzero(w&(M==m)&(b==v))
   if len(ix):
    a0=u[ix]; h0=wt[ix]*e[ix]
    group.append(np.array([h0@np.roll(a0,i) for i in range(len(ix))]))
 null=base+sum(v[rng.integers(len(v),size=4096)] for v in group)
 orc=base+r(u);v=A.sum(0)>=2
 out[lbl]=dict(n=int(w.sum()),base=base,oracle=orc,oracle_null_median=float(np.median(null)),oracle_null_ge=float(np.mean(null>=orc-1e-10)),major=base+r(v)-h(v),any=base+r(u)-h(u),union=int(sum(w&u)),major_n=int(sum(w&v)),unique_flips=[int(sum(w&z&(A.sum(0)==1))) for z in A],exclusive_repairs=[int(sum(w&e&z&(A.sum(0)==1))) for z in A])
print(json.dumps(out))
