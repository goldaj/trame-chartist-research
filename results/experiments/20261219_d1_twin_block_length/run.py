import hashlib, json, sys
from pathlib import Path
import numpy as np

def ts(date): return int(np.datetime64(date,'s').astype(int))
p=Path(sys.argv[1])
lo,hi=ts('2020-01-01'),ts('2022-01-01')
with np.load(p,allow_pickle=False) as z:
 hh=hashlib.sha256()
 for k in z.files: hh.update(k.encode()); hh.update(z[k].tobytes())
 digest=hh.hexdigest()
 assert digest=='9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0'
 t=z['t']
 assert t.max()<hi and np.all(np.diff(t)>0)
 m=t>=lo
 t=t[m]; y=z['y'][m].astype(bool); pred=z['additive'][m]>z['prior'][m]
assert len(t)==731 and np.array_equal(t,np.arange(lo,hi,86400))
counts=np.array([y,~y,pred&y,~pred&~y]).T.astype('int64')
def accuracy(a): return 50*(a[...,2]/a[...,0]+a[...,3]/a[...,1])
out={}
for h in (1,7,28):
 k=(t-lo)//(h*86400)
 _,k=np.unique(k,return_inverse=True)
 n=int(k.max())+1
 agg=np.zeros((n,4),dtype='int64')
 np.add.at(agg,k,counts)
 rng=np.random.default_rng(20261219+h)
 vals=[]
 for _ in range(125):
  pooled=agg[rng.integers(0,n,(32,n))].sum(axis=1)
  assert (pooled[:,:2]>0).all()
  vals.extend(accuracy(pooled).tolist())
 assert len(vals)==4000
 out[str(h)]={"blocks":n,"lower95_percentile":float(np.quantile(vals,.05))}
a=float(accuracy(counts.sum(axis=0)))
print(json.dumps({"days":len(t),"point":a,"lower_by_block_days":out,"bank_sha256":digest},indent=2))
