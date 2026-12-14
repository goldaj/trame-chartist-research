import sys,json,hashlib
from pathlib import Path
src,pcut,*args=sys.argv[1:]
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
hp=Path(pcut)
assert hashlib.sha256(hp.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
hz=np.load(hp);h=hz['t']-3600
assert (hz['t']<1640995200).all() and (h%3600==0).all() and (np.diff(h)>0).all()
bank=dict(zip(h,hz['cut']-hz['prior']))
def cascade(delay):
 z=np.full((len(o),3),np.nan)
 for j in np.flatnonzero(m):
  g=o[j]-delay*d
  keys=np.arange(g-25*3600,g-3600,3600)
  assert len(keys)==24 and max(keys)+7200<=o[j]
  if all(k in bank for k in keys):
   f=np.asarray([bank[k] for k in keys])
   agree=(f>0)==b[j]
   z[j]=[agree.mean(),(1 if b[j] else -1)*f.mean(),agree[12:].mean()-agree[:12].mean()]
 return z
F=np.c_[b,abs(P['p']-P['prior']),A.sum(0),cascade(0),cascade(7)]
good=m&A.any(0)&np.isfinite(F).all(1)
quarter=int(np.datetime64('2021-04-01','s').astype(int))
splits={'Q2':m&(o>=quarter)&(o<point),'S2':m&(o>=point)}
bounds=np.asarray([np.datetime64(f'2021-{k:02}-01','s').astype(int) for k in range(4,13)]+[1640995200])
out={}
for name,cols in [('joint',[0,1,2]),('cascade',list(range(6))),('lag',[0,1,2,6,7,8])]:
 pr=np.full(len(o),np.nan)
 for lo,hi in zip(bounds,bounds[1:]):
  tr=good&(t<lo);te=good&(o>=lo)&(o<hi)
  assert len(np.unique(e[tr]))==2 and not np.any(tr&te)
  U0=F[:,cols];u=(U0-U0[tr].mean(0))/U0[tr].std(0)
  X=np.c_[np.ones(len(o)),u];V=X[tr];Y=e[tr]
  def loss(x):
   l=V@x
   return float(np.mean(np.logaddexp(0,l)-Y*l)+.05*x[1:]@x[1:]),V.T@(expit(l)-Y)/len(Y)+.1*np.r_[0,x[1:]]
  f=minimize(loss,np.zeros(V.shape[1]),method='BFGS',jac=True,tol=1e-8)
  assert f.success or np.linalg.norm(f.jac)<1e-7
  pr[te]=expit(X[te]@f.x)
 out[name]={}
 for nm,test in splits.items():
  use=test&good
  assert np.isfinite(pr[use]).all()
  wk=np.where(y,50/sum(test&y),50/sum(test&~y));g=np.where(e,wk,-wk);baseline=float(wk[test&~e].sum())
  f=use&(pr>.5)
  groups=[]
  for mo in np.unique(P['month'][use]):
   for v in (0,1):
    ix=np.flatnonzero(use&(P['month']==mo)&(b==v));k=int(sum(f[ix]))
    if k:groups.append((ix,k))
  rng=np.random.default_rng(17)
  null=np.asarray([baseline+sum(g[rng.choice(ix,k,replace=False)].sum() for ix,k in groups) for _ in range(4096)])
  out[name][nm]=dict(n=int(sum(test)),disputes=int(sum(use)),base=baseline,ba=baseline+float(g[f].sum()),auc=float(roc_auc_score(e[use],pr[use])),r=int(sum(f&e)),h=int(sum(f&~e)),pctl=np.quantile(null,[.05,.5,.95]).tolist())
print(json.dumps(out))
