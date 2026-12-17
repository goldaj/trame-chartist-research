"""Nearest grammar disagreement analogues with a causal label delay."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
z=np.load(Path(sys.argv[1]));h=hashlib.sha256()
for k in z.files:
 h.update(k.encode());h.update(z[k].tobytes())
assert h.hexdigest()=='9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0'
t=z['t']; y=z['y'].astype(bool); base=z['additive']>z['prior']
at=lambda yr:int(np.datetime64(f'{yr}-01-01','s').astype(int))
assert t.min()>=at(2017) and t.max()<at(2022) and np.all(t%86400==0) and np.all(np.diff(t)>0)
names=['additive','daily','compass','price','volume','lean']
p=np.column_stack([z[k] for k in names])
assert np.isfinite(p).all() and np.isfinite(z['prior']).all()
clip=lambda a:np.clip(a,1e-8,1-1e-8)
x=logit(clip(p))-logit(clip(z['prior']))[:,None]
assert np.array_equal(x[:,0]>0,base)
scale=x[t<at(2020)].std(0)
assert np.all(scale>0)
x=x/scale
reflect=x*np.where(base[:,None],1.,-1.)
tr1=np.searchsorted(t,at(2020))
def replay(M,yyy,online):
 wrong=yyy!=base
 out=base.copy()
 counts=np.zeros(len(t),int)
 for i in range(len(t)):
  limit=np.searchsorted(t,t[i]-2*86400,side="right")
  end=limit if online else min(limit,tr1)
  if end<64:continue
  assert t[end-1]<=t[i]-2*86400
  w=M[:end]-M[i]
  ds=np.einsum("ij,ij->i",w,w)
  ids=np.argsort(ds,kind="stable")[:64]
  counts[i]=wrong[ids].sum()
  if counts[i]>=37:out[i]=not out[i]
 return out,counts
pre,c=replay(reflect,y,True)
k=len(y)//2; alt=y.copy();alt[k:]=~alt[k:]
assert np.array_equal(pre[:k+1],replay(reflect,alt,True)[0][:k+1])
frozen,_=replay(reflect,y,False)
raw,_=replay(x,y,True)
def score(pred):
 d=(pred==y).astype(int)-(base==y).astype(int)
 def measure(qm):
  def ba(u):return 50*(u[qm&y].mean()+(~u[qm&~y]).mean())
  _,gid=np.unique(t[qm]//604800,return_inverse=True)
  agg=lambda x:np.bincount(gid,weights=x[qm])
  aa,bb,cc,dd=agg(d*y),agg(d*~y),agg(y),agg(~y)
  sample=np.random.default_rng(92619).integers(len(aa),size=(4096,len(aa)))
  b=50*(aa[sample].sum(1)/cc[sample].sum(1)+bb[sample].sum(1)/dd[sample].sum(1))
  return dict(n=int(qm.sum()),repairs=int((qm&(d>0)).sum()),
   harms=int((qm&(d<0)).sum()),TWIN=ba(base),candidate=ba(pred),paired_ci=np.quantile(b,[.025,.975]).tolist())
 return [measure(qm) for qm in [t>=at(2020),(t>=at(2020))&(t<at(2021)),t>=at(2021)]]
out={name:score(v) for name,v in [('reflected_online',pre),('reflected_frozen',frozen),('raw_online',raw)]}
out['online_neighbor_error_quantiles']=np.quantile(c[t>=at(2020)],[.25,.5,.75]).tolist()
print(json.dumps(out,indent=2))
