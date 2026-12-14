import sys,json,hashlib
from pathlib import Path
src,*args=sys.argv[1:]
data=Path(src).read_bytes()
assert hashlib.sha256(data).hexdigest()=='ba18be99652ccf633f8788cf48cd11b863c9fba7d7f6c46739b6f9f2619a92db'
sys.argv=[src,*args]
needle=b'M=Path(m2).read_bytes()'
assert data.count(needle)==1
exec(compile(data.split(needle)[0],src,'exec'))
A=np.stack([m&(P['zk'][x]!=b) for x in [('long','BIT'),('long','KRA'),('near','BIT')]]+[m&(W['pred']['joint']!=b),m&(T['stash']['long']['position']!=b),m&(D['stash']['long']['dislocation']!=b),f,m&(new!=b)])
labels=['BIT_long','KRA_long','BIT_near','WORLD','position','dislocation','FIFO','ADS']
from scipy.special import expit
from scipy.optimize import minimize
from sklearn.metrics import roc_auc_score
d=86400
t=o+d
point=1625097600
def novelty(delay):
 z=np.full((len(o),2),np.nan)
 for j in np.flatnonzero(m):
  v=m&(o>=o[j]-(30+delay)*d)&(o<o[j]-delay*d)
  if sum(v)>=10:
   dist=(A[:,v]!=A[:,j,None]).sum(0)
   z[j]=[dist.mean(),dist.min()]
 return z
F=np.c_[b,abs(P['p']-P['prior']),A.sum(0),novelty(0),novelty(7)]
fit=m&A.any(0)&np.isfinite(F).all(1)&(t<point)
test=m&(o>=point);use=test&A.any(0)&np.isfinite(F).all(1)
wk=np.where(y,50/sum(test&y),50/sum(test&~y));g=np.where(e,wk,-wk);baseline=float(wk[test&~e].sum())
out={}
for name,cols in [('joint',[0,1,2]),('mean',[0,1,2,3]),('mean_min',[0,1,2,3,4]),('lag',[0,1,2,5,6])]:
 U0=F[:,cols];u=(U0-U0[fit].mean(0))/U0[fit].std(0)
 X=np.c_[np.ones(len(o)),u];V=X[fit];Y=e[fit]
 def loss(x):
  l=V@x
  return float(np.mean(np.logaddexp(0,l)-Y*l)+.05*x[1:]@x[1:]),V.T@(expit(l)-Y)/len(Y)+.1*np.r_[0,x[1:]]
 fit0=minimize(loss,np.zeros(V.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert fit0.success or np.linalg.norm(fit0.jac)<1e-7
 pred=expit(X@fit0.x);f=use&(pred>.5)
 groups=[]
 for mo in np.unique(P['month'][use]):
  for v in (0,1):
   ix=np.flatnonzero(use&(P['month']==mo)&(b==v));k=int(sum(f[ix]))
   if k:groups.append((ix,k))
 rng=np.random.default_rng(17)
 null=np.asarray([baseline+sum(g[rng.choice(ix,k,replace=False)].sum() for ix,k in groups) for _ in range(4096)])
 out[name]=dict(ba=baseline+float(g[f].sum()),auc=float(roc_auc_score(e[use],pred[use])),r=int(sum(f&e)),h=int(sum(f&~e)),pctl=np.quantile(null,[.05,.5,.95]).tolist())
print(json.dumps(dict(train=int(sum(fit)),disputes=int(sum(use)),test=int(sum(test)),base=baseline,out=out)))
