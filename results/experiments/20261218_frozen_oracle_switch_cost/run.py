"""Noncausal oracle: no training, data beyond 2021, or live forecast."""
import hashlib
import itertools
import json
from pathlib import Path
import sys
import numpy as np
at=lambda yr:int(np.datetime64(f"{yr}-01-01","s").astype(int))
def dp(a,K):
 d=np.broadcast_to(a[0],(K+1,a.shape[1])).copy()
 for reward in a[1:]:
  d[1:]=np.maximum(d[1:],d[:-1].max(axis=1,keepdims=True))
  d+=reward
 return d.max(axis=1)
small=np.array([[5,0,1],[0,9,0],[4,0,4],[0,0,4]])
for k,got in enumerate(dp(small,3)):
 want=max(sum(small[i,j] for i,j in enumerate(path)) for path in itertools.product(range(3),repeat=4)
   if sum(x!=y for x,y in zip(path,path[1:]))<=k)
 assert got==want
root=Path(sys.argv[1])
S=[("H1","exotic115",128,17520,("cut","hour","whole","min1","min5","only_shape","only_h1","min15")),
   ("D1","daily39",64,731,("additive","daily","compass","price","volume","delayed","lean"))]
out={}
for name,folder,K,N,keys in S:
 f=root/folder/"private_predictions.npz"
 if name=="H1":assert hashlib.sha256(f.read_bytes()).hexdigest()=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
 with np.load(f) as z:
  if name=="D1":
   h=hashlib.sha256()
   for k in z.files:
    h.update(k.encode());h.update(z[k].tobytes())
   assert h.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
  t=z["t"];mask=(t>=at(2020))&(t<at(2022))
  y=z["y"][mask].astype(bool)
  p=np.column_stack([z[k][mask]>z["prior"][mask] for k in keys])
 assert len(y)==N
 pos=int(y.sum());neg=N-pos;den=2*neg*pos
 correct=p==y[:,None]
 a=correct*np.where(y,neg,pos)[:,None]
 scores=dp(a,K)
 free=int(a.max(axis=1).sum())
 hit=np.flatnonzero(5*scores>=3*den)
 out[name]=dict(rows=N,base=int(a[:,0].sum())/den,best_fixed=int(scores[0])/den,
  libre=free/den,first_at_least_60=int(hit[0]) if hit.size else None,
  k_scores={int(k):int(scores[k])/den for k in (0,1,2,4,8,16,32,64,128) if k<=K},
  all_integer_scores=scores.tolist(),denominator=den)
print(json.dumps(out,indent=2))
