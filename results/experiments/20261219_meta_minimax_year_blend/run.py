"""Finite non-negative expert blends, promoting only out-of-time discrimination."""
import json, sys, hashlib
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit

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
 def logit(q):
  q=np.clip(q,1e-6,1-1e-6)
  return np.log(q/(1-q))
 return t,y,logit(q)-logit(pp[:,None]),hs.hexdigest()

def assess(t,y,base,p):
 def ba(p):
  return 50*(np.mean(p[y])+np.mean(~p[~y]))
 weeks=(t-t[0])//604800; k=int(weeks.max())+1
 v=p.astype(int)-base.astype(int)
 cells=np.array([np.bincount(weeks,weights=w,minlength=k) for w in [y,~y,v*y,-v*~y]])
 sample=np.random.default_rng(9126520).integers(0,k,(2000,k))
 yp,yn,dp,dn=cells[:,sample].sum(axis=2)
 assert (yp>0).all() and (yn>0).all()
 return {"ba":ba(p),"repairs":int(((p==y)&(base!=y)).sum()),
  "harms":int(((p!=y)&(base==y)).sum()),"overrides":int((p!=base).sum()),
  "lower95_pp":float(np.quantile(50*(dp/yp+dn/yn),.05))}

def fit_loss(M,y):
 y=y.astype(float); q=np.where(y>0,.5/np.sum(y),.5/np.sum(1-y))
 def f(w):
  l=M@w
  return (float(q@(np.logaddexp(0,l)-y*l)), M.T@(q*(expit(l)-y)))
 return f
def run(path,hour,b,names):
 t,y,M,h=load(path,hour,b,names)
 yr=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
 dev=yr==2019; e=yr<2019; k=M.shape[1]
 assert set(yr)=={2017,2018,2019} and int(dev.sum())==(8760 if hour==1 else 365)
 fs=[fit_loss(M[yr==i],y[yr==i]) for i in (2017,2018)]
 avg=fit_loss(M[e],y[e]); init=np.full(k,1/k); tol={"ftol":1e-11,"maxiter":300}
 simplex={"type":"eq","fun":lambda w:float(w.sum()-1),"jac":lambda w:np.ones_like(w)}
 p=minimize(avg,init,jac=True,method="SLSQP",bounds=[(0,1)]*k,constraints=[simplex],options=tol)
 assert p.success,p.message
 common={"type":"eq","fun":lambda z:float(z[:-1].sum()-1),"jac":lambda z:np.r_[np.ones(k),0.]}
 cons=[common]+[{"type":"ineq","fun":lambda z,f=f:float(z[-1]-f(z[:-1])[0]),
   "jac":lambda z,f=f:np.r_[-f(z[:-1])[1],1.]} for f in fs]
 initial=np.r_[init,max(f(init)[0] for f in fs)]
 o=minimize(lambda z:(float(z[-1]),np.r_[np.zeros(k),1.]),initial,jac=True,method="SLSQP",
    bounds=[(0,1)]*k+[(0,None)],constraints=cons,options=tol)
 assert o.success,o.message
 opt=o.x[:-1]; vals={n:[f(w)[0] for f in fs] for n,w in {"reference":np.eye(k)[0],"uniform":init,"pooled":p.x,"minimax":opt}.items()}
 assert max(vals["minimax"])<=max(vals["pooled"])+1e-9 and abs(opt.sum()-1.)<1e-9 and abs(p.x.sum()-1.)<1e-9
 assert (opt>=0).all() and (p.x>=0).all()
 base=M[dev,0]>0
 pred={"reference":base,"uniform":M[dev]@init>0,"pooled":M[dev]@p.x>0,"minimax":M[dev]@opt>0}
 return {"train":int(e.sum()),"dev":int(dev.sum()),"bank_sha256":h,"methods_by_training_loss_2017_2018":vals,
    "weights":{"pooled":dict(zip((b,*names),p.x.tolist())),"minimax":dict(zip((b,*names),opt.tolist()))},
    "results":{m:assess(t[dev],y[dev],base,pr) for m,pr in pred.items()}}
print(json.dumps({
 "H+1":run(sys.argv[1],1,"cut",("hour","min1","min5","only_shape","only_h1","min15")),
 "J+1":run(sys.argv[2],24,"additive",("daily","compass","price","volume","twin","lean")),
},indent=2))
