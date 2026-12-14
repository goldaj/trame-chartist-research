import numpy as np,sys,json,hashlib
from pathlib import Path
from scipy.special import expit,logit
from scipy.optimize import minimize
f=Path(sys.argv[1]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (t%3600==0).all() and (np.diff(t)>0).all()
O=t-3600;y=z['y'].astype(bool);p=z['cut'];prior=z['prior'];base=p>prior
a=np.searchsorted(t,(O[:,None]-3600*np.arange(1,11))[0:len(t)])
found=t[a]==O[:,None]-3600*np.arange(1,11)
assert (t[a[found]]<np.broadcast_to(O[:,None],a.shape)[found]).all()
ok=found.all(1);B=O>=1546300800;A=(t<1546300800)&ok;S=B&ok
def ba(q):return float(np.mean([(q[B&(y==v)]==v).mean() for v in (0,1)]))
def measure(q,pp):
 d=q!=base;rp=B&d&(q==y);ha=B&d&(base==y)
 mon=O.astype('datetime64[s]').astype('datetime64[M]')
 rows=np.array([[sum(m&rp&(y==v))-sum(m&ha&(y==v)) for v in (0,1)]+[sum(m&(y==v)) for v in (0,1)] for k in np.unique(mon[B]) for m in [B&(mon==k)]])
 b=rows[np.random.default_rng(42).integers(0,len(rows),(4096,len(rows)))].sum(1)
 return dict(ba=ba(q),brier=float(np.square(pp[B]-y[B]).mean()),repairs=int(rp.sum()),harms=int(ha.sum()),p05_p95_pp=np.quantile(50*(b[:,:2]/b[:,2:]).sum(1),[.05,.95]).tolist())
out=dict(train=int(sum(A)),matched=int(sum(S)),monitor=int(sum(B)),base=measure(base,p),arms={})
lp=logit(np.clip(p,1e-10,1-1e-10))
def features(z):
 k=np.cumsum(z,axis=1); over=np.abs(k)>=3
 any_=over.any(1); ix=over.argmax(1)
 return np.column_stack([k[:,-1]/10,k.min(1)/10,k.max(1)/10,np.where(any_,np.sign(k[np.arange(len(k)),ix]),0),np.where(any_,(1+ix)/10,0)])
raw=(2*y[a].astype(int)-1)[:,::-1]
real=features(raw); k=np.random.default_rng(42).permutation(10); shuffled=features(raw[:,k])
out['permutation']=k.tolist();out['passages']=int(sum(S&(real[:,3]!=0)))
out['matches_nonzero_net']=int(sum(S&(real[:,3]!=0)&(np.sign(real[:,0])==real[:,3])))
out['opposed_net']=int(sum(S&(real[:,3]!=0)&(np.sign(real[:,0])==-real[:,3])))
out['zero_net']=int(sum(S&(real[:,3]!=0)&(real[:,0]==0)))
for name,x in [('net',real[:,:1]),('summary',real[:,:3]),('first',real),('permutation_rank',np.c_[real[:,:3],shuffled[:,3:]])]:
 x=x/x[A].std(0)
 X=x[A];P=lp[A];Y=y[A]
 def loss(beta):
   l=P+X@beta
   return float(np.mean(np.logaddexp(0,l)-Y*l)+.01*(beta@beta)),X.T@(expit(l)-Y)/len(Y)+.02*beta
 fit=minimize(loss,np.zeros(X.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-6
 pp=p.copy();pp[S]=expit(lp[S]+x[S]@fit.x)
 assert np.array_equal(pp[~S],p[~S])
 out['arms'][name]=measure(pp>prior,pp)|{'coef':fit.x.tolist()}
print(json.dumps(out))
