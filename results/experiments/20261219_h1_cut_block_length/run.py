import hashlib, json, sys
from pathlib import Path
import numpy as np

def ts(date): return int(np.datetime64(date,'s').astype(int))
p=Path(sys.argv[1])
digest=hashlib.sha256(p.read_bytes()).hexdigest()
assert digest=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
lo,hi=ts('2020-01-01'),ts('2022-01-01')
with np.load(p,allow_pickle=False) as z:
 t=z['t']
 assert t.max()<hi and np.all(np.diff(t)>0)
 m=t>=lo
 t=t[m]; y=z['y'][m].astype(bool); pred=z['cut'][m]>z['prior'][m]
assert len(t)==17520 and np.all((t-lo)%3600==0)
counts=np.array([y,~y,pred&y,~pred&~y]).T.astype('int64')
def accuracy(a): return 50*(a[...,2]/a[...,0]+a[...,3]/a[...,1])
out={}
for h in (1,24,168,672):
 k=(t-lo)//(h*3600)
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
print(json.dumps({"hours":len(t),"point":a,"lower_by_block_hours":out,"bank_sha256":digest},indent=2))
