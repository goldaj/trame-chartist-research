import numpy as np,sys,json,hashlib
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
Q=maps[1]['min5'];B=maps[0]['cut'];u=A[0];tr=(t<1577836800)&u
x,y0=abs(B-p),abs(Q-p);wx=np.where(y,.5/sum(tr&y),.5/sum(tr&~y))
i=np.digitize(x,np.quantile(x[tr],[1/3,2/3]));j=np.digitize(y0,np.quantile(y0[tr],[1/3,2/3]))
arms={'margin':u&(y0>x)}
for lbl,key in [('joint',9*b+3*i+j),('unsigned',3*i+j)]:
 flip=np.zeros(len(t),bool)
 for k in np.unique(key):
  w=tr&(key==k)
  if sum(w)>=30 and wx[w&e].sum()>wx[w&~e].sum():flip|=u&(key==k)
 arms[lbl]=flip
def rotations(w,signal,ok,g):
 rng=np.random.default_rng(42);n=np.zeros(4096)
 for mo in np.unique(M[w]):
  for d in (0,1):
   ix=np.flatnonzero(w&(M==mo)&(b==d)&ok)
   if len(ix):
    a=signal[ix];h=g[ix];xs=np.array([h@np.roll(a,k) for k in range(len(ix))])
    n+=xs[rng.integers(len(xs),size=len(n))]
 return n
res={}
for lbl,w in [('total',np.ones(len(t),bool))]+[(str(k),Y==k) for k in np.unique(Y)]:
 wt=np.where(y,50/sum(w&y),50/sum(w&~y))*w;base=wt[~e].sum();gg=np.where(e,wt,-wt)
 n=rotations(w,u,w,wt*e)+base;orc=base+wt[u&e].sum()
 r=dict(n=int(w.sum()),eligible=int(sum(w&u)),base=base,oracle=orc,null=float(np.median(n)),ge=float(np.mean(n>=orc-1e-10)))
 if lbl in ('2020','2021'):
  for k,v in arms.items():
   val=base+gg[v].sum();z=base+rotations(w,v,u,gg)
   r[k]=dict(ba=val,r=int(sum(w&v&e)),h=int(sum(w&v&~e)),pctl=float(np.mean(z>=val-1e-10)))
 res[lbl]=r
print(json.dumps(res))
