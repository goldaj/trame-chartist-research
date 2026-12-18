"""Exact per-class attribution of a frozen expert bank repair oracle."""
import json, sys, hashlib
from pathlib import Path
import numpy as np

def load(path,hours,base,names):
 p=Path(path)
 with np.load(p,allow_pickle=False) as z:
  hs=hashlib.sha256()
  if hours==1: hs.update(p.read_bytes())
  else:
   for k in z.files: hs.update(k.encode()); hs.update(z[k].tobytes())
  assert hs.hexdigest()==(
   "a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01" if hours==1
   else "9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0")
  t=z["t"]; assert t.max()<int(np.datetime64("2022-01-01","s").astype(int))
  d=int(np.datetime64("2020-01-01","s").astype(int))
  keep=t<d; t=t[keep]; pp=z["prior"][keep]
  q=np.column_stack([z[k][keep] for k in (base,*names)])
  assert np.isfinite(q).all() and np.isfinite(pp).all()
  y=z["y"][keep]; assert y.dtype==bool
 assert np.all(np.diff(t)>0) and np.all(t%(hours*3600)==0)
 ap=q>pp[:,None]
 return t,y,ap[:,0],ap[:,1:],hs.hexdigest()

from fractions import Fraction
from itertools import combinations

def compute(y,ref,p):
 n=[int((y==i).sum()) for i in [0,1]]
 w=[Fraction(50,j) for j in n]
 err=ref!=y
 S=(p==y[:,None])&err[:,None]
 M=S.sum(1)
 def gain(m): return sum(w[i]*int((m&(y==i)).sum()) for i in [0,1])
 b=gain(~err); U=gain(M>0)
 pairGain={(i,j):gain(S[:,i]|S[:,j]) for i,j in combinations(range(p.shape[1]),2)}
 def attr(j):
  sh=sum(w[i]*Fraction(int((S[:,j]&(y==i)&(M==k)).sum()),k)
      for i in [0,1] for k in range(1,p.shape[1]+1))
  return sh
 shares=[attr(j) for j in range(p.shape[1])]
 assert sum(shares)==U
 stats=[{"covered":int(S[:,j].sum()),"only":int((S[:,j]&(M==1)).sum()),"shapley_gain_pp":float(s)}
          for j,s in enumerate(shares)]
 jaccard={}
 for i,j in pairGain:
  x=int((S[:,i]&S[:,j]).sum());v=int((S[:,i]|S[:,j]).sum())
  jaccard[(i,j)]=x/v if v else None
 return b,U,pairGain,stats,jaccard,int(err.sum()),int((err&(M==0)).sum())

def run(path,hour,base_key,names):
 t,y,base,p,h=load(path,hour,base_key,names)
 start=int(np.datetime64("2019-01-01","s").astype(int)); dev=t>=start
 assert int(dev.sum())==(8760 if hour==1 else 365)
 train=compute(y[~dev],base[~dev],p[~dev])
 b,u,pairs,stats,jac,errors,uncovered=compute(y[dev],base[dev],p[dev])
 k0=max(train[2],key=lambda k:(train[2][k],-k[0],-k[1]))
 kt=max(pairs,key=lambda k:(pairs[k],-k[0],-k[1]))
 def pairname(k):return [names[i] for i in k]
 return {"train":int((~dev).sum()),"dev":int(dev.sum()),"bank_sha256":h,
   "dev_reference_ba":float(b),"dev_oracle_full":float(b+u),"dev_reference_errors":errors,"dev_uncovered_errors":uncovered,
   "train_select_pair":pairname(k0),"its_dev_pair_oracle":float(b+pairs[k0]),
   "dev_best_pair":pairname(kt),"dev_best_pair_oracle":float(b+pairs[kt]),
   "dev_experts":dict(zip(names,stats)),"dev_jaccard":{"×".join(pairname(k)):v for k,v in jac.items()}}
print(json.dumps({
 "H+1":run(sys.argv[1],1,"cut",("hour","min1","min5","only_shape","only_h1","min15")),
 "J+1":run(sys.argv[2],24,"additive",("daily","compass","price","volume","twin","lean")),
},indent=2))
