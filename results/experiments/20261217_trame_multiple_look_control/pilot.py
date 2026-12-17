"""Repeated-look synthetic search on pre-2022 frozen monitor predictions."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
root=Path(sys.argv[1])
def ts(s):return int(np.datetime64(s,'s').astype(int))
F={'H1':('exotic115','cut','min15','a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'),
   'D1':('daily39','additive','daily','d5428f7fae26f6d0bdad6c50e00ec3a988f07be5745c41bcf2952e156e6f15c4')}
def run(kind,b):
 path=root/b[0]/'private_predictions.npz';z=np.load(path)
 if hashlib.sha256(path.read_bytes()).hexdigest()!=b[3]:
  assert kind=='D1'
  fp=hashlib.sha256()
  for k in z.files:fp.update(k.encode());fp.update(z[k].tobytes())
  assert fp.hexdigest()=='9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0'
 assert z['t'].max()<ts('2022-01-01')
 ix=z['t']>=ts('2020-01-01');Y=z['y'][ix].astype(bool)
 A=z[b[1]][ix]>z['prior'][ix];B=z[b[2]][ix]>z['prior'][ix]
 month=z['t'][ix].astype('datetime64[s]').astype('datetime64[M]')
 T=0.5/Y.sum();F=0.5/(~Y).sum()
 rng=np.random.default_rng(20261217);g=np.zeros((1000,64),float)
 seen=0;flips=0;mean=0
 for m in np.unique(month):
  for sign in (False,True):
   ok=(month==m)&(A!=B)&(A==sign)
   n=int(ok.sum());k=n//10
   if k==0:continue
   nerr=int(np.sum(Y[ok]!=sign));seen+=1;flips+=k
   # Identical to choosing k positions uniformly and counting errors picked.
   # It does not choose or target historical mispredictions.
   e=rng.hypergeometric(nerr,n-nerr,k,size=g.shape)
   repair=F if sign else T; harm=T if sign else F
   g+=repair*e-harm*(k-e)
   mean+=k*(nerr/n*repair-(1-nerr/n)*harm)
 def summary(a):
  x=np.max(g[:,:a],axis=1)
  return dict(mean=float(np.mean(x)),q025_med_q975=np.quantile(x,[.025,.5,.975]).tolist(),above={str(v):float((x>=v).mean()) for v in (.0025,.005,.01)})
 return dict(n=len(Y),disagreements=int((A!=B).sum()),baseline=float((A[Y].mean()+(~A[~Y]).mean())/2),
  flips_per_draw=flips,active_strata=seen,analytical_mean=mean,results={str(a):summary(a) for a in (1,8,64)})
print(json.dumps({h:run(h,b) for h,b in F.items()},indent=2))
