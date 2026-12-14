import sys,json,hashlib
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import minimize
pins=['ab55abf2dda752d2f94943d5ed4aa1c329cf87247e53770176f80d5bf932b734','ecf2d49b2de59bf6fa53685f0501abda12d216f5821fc848b6519958e8628ee2','696e87a015c9a25db66b923bb04cde1627bd19896b536178088bfdc76f7c450e','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383']
files=[Path(a) for a in sys.argv[1:]]
assert len(files)==4
for f,h in zip(files,pins):assert hashlib.sha256(f.read_bytes()).hexdigest()==h
def parse(f):
 r={}
 for l in f.read_text().splitlines():
  a=l.split(','); k=int(a[0]);assert k<1640995200 and k%3600==0 and k not in r
  r[k]=np.log(float(a[4])/float(a[1]))
 return r
e,b,n=map(parse,files[:3]);z=np.load(files[3]);t=z['t'];assert max(t)<1640995200
o=t-86400;y=z['y'].astype(bool);p=z['additive'];s=z['prior'];B=p>s
M=o.astype('datetime64[s]').astype('datetime64[M]')
off=logit(np.clip(p,1e-8,1-1e-8))
idx=[]; X=[]
for i,d in enumerate(o):
 k=list(range(d-25*3600,d-3600,3600))
 if any(j not in n or j-3600 not in n or j not in e or j not in b for j in k):continue
 rows=np.array([[n[j] for j in k],[e[j]-b[j] for j in k],[n[j-3600] for j in k]])
 X.append(np.c_[rows.sum(1),np.sign(rows).mean(1),rows[:,-6:].sum(1)]);idx.append(i)
I=np.array(idx);X=np.array(X)
def score(w,q,u=None):
 a=q!=B; f=w&a&(q==y);h=w&a&(q!=y)
 Z=np.array([[sum((f|h)&m&(y==c)&f)-sum(h&m&(y==c)) for c in (0,1)]+[sum(m&(y==c)) for c in (0,1)] for k in np.unique(M[w]) for m in [w&(M==k)]])
 rng=np.random.default_rng(42); R=Z[rng.integers(0,len(Z),(4096,len(Z)))].sum(1); ok=np.all(R[:,2:]>0,axis=1)
 return dict(ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),repairs=int(f.sum()),harms=int(h.sum()),n=int(w.sum()),q05_delta_pp=float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),0.05)),brier=float(np.square(u[w]-y[w]).mean()) if u is not None else None)
out={}

tr=(o[I]>=1483228800)&(t[I]<1577836800);te=o[I]>=1577836800
q={}
for j,k in enumerate(['native','synthetic','lag']):
 A=X[:,j]; Z=(A-A[tr].mean(0))/A[tr].std(0)
 V=Z[tr];Y=y[I][tr];P=off[I][tr]
 def loss(c):
  l=P+V@c
  return float(np.mean(np.logaddexp(0,l)-Y*l)+.03*(c@c)),V.T@(expit(l)-Y)/len(Y)+.06*c
 f=minimize(loss,np.zeros(3),method='BFGS',jac=True,tol=1e-8);assert f.success or np.linalg.norm(f.jac)<1e-6
 u=p.copy();u[I[te]]=expit(off[I][te]+Z[te]@f.x);q[k]=u>s
out={}
for yr,a,b0 in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
 w=(o>=a)&(o<b0);E=w&(B!=y);rng=np.random.default_rng(16)
 c=np.where(y,.5/sum(w&y),.5/sum(w&~y)); g=[np.flatnonzero(m&B0&np.isin(np.arange(len(o)),I)) for mm in np.unique(M[w]) for d in (False,True) for m in [w&(M==mm)] for B0 in [B==d]]
 U=E&(q['synthetic']==y); J=U.copy();d={}
 for k in ('native','lag'):
  f=w&(q[k]!=B);r=f&E;P=E&~J
  sim=[]
  for j in range(512):
   z0=np.zeros(len(o),bool)
   for inds in g:z0[inds]=rng.permutation(f[inds])
   sim.append(int(sum(z0&P)))
  d[k]={'new_repairs':int(sum(P&r)),'own_repairs':int(sum(r)),'own_harms':int(sum(f&~E)), 'control_q05_q50_q95':np.quantile(sim,[.05,.5,.95]).tolist()}
  J|=r
 out[yr]={'synthetic_repairs':int(sum(U)),'oracle_synthetic':float(100*np.sum(c*(U|(w&(B==y))))),'additional':d,'oracle_all':float(100*np.sum(c*(J|(w&(B==y)))))}
print(json.dumps(out))
