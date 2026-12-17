"""Fixed-share next-day expert mixing with explicit label delay."""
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
q=expit(logit(clip(p))-logit(clip(z['prior']))[:,None])
assert np.array_equal(q[:,0]>.5,base)
logq=np.log(clip(q));log1=np.log1p(-clip(q))
def replay(yyy,alpha):
 w=np.ones(q.shape[1])/q.shape[1]
 out=np.empty(len(t)); maxw=np.empty(len(t));last=-1
 for i in range(len(t)):
  limit=t[i]-2*86400
  while last+1<i and t[last+1]<=limit:
   last+=1
   w*=np.exp(.5*(logq[last] if yyy[last] else log1[last]))
   w=(1-alpha)*w/w.sum()+alpha/len(w)
  assert last<0 or t[last]<=limit
  out[i]=q[i]@w;maxw[i]=w.max()
 return out,maxw
pre,w=replay(y,1/30)
k=len(y)//2; alt=y.copy();alt[k:]=~alt[k:]
assert np.array_equal(pre[:k+1],replay(alt,1/30)[0][:k+1])
no_share,_=replay(y,0)
def score(v):
 pred=v>.5; d=(pred==y).astype(int)-(base==y).astype(int)
 def measure(qm):
  def ba(u):return 50*(u[qm&y].mean()+(~u[qm&~y]).mean())
  _,gid=np.unique(t[qm]//604800,return_inverse=True)
  agg=lambda x:np.bincount(gid,weights=x[qm])
  aa,bb,cc,dd=agg(d*y),agg(d*~y),agg(y),agg(~y)
  sample=np.random.default_rng(83641).integers(len(aa),size=(4096,len(aa)))
  b=50*(aa[sample].sum(1)/cc[sample].sum(1)+bb[sample].sum(1)/dd[sample].sum(1))
  return dict(n=int(qm.sum()),repairs=int((qm&(d>0)).sum()),
   harms=int((qm&(d<0)).sum()),TWIN=ba(base),candidate=ba(pred),paired_ci=np.quantile(b,[.025,.975]).tolist())
 return [measure(qm) for qm in [t>=at(2020),(t>=at(2020))&(t<at(2021)),t>=at(2021)]]
out={name:score(v) for name,v in [('fixed_share',pre),('no_share',no_share),('fixed_mean',q.mean(1))]}
out['weight_peak_quantiles']=np.quantile(w[t>=at(2020)],[.25,.5,.75]).tolist()
print(json.dumps(out,indent=2))
