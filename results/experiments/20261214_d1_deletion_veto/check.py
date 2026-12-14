import sys,json,hashlib
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import minimize
from scipy.stats import rankdata
files=[Path(a) for a in sys.argv[1:]]
assert len(files)==2
for f,h in zip(files,['ecf2d49b2de59bf6fa53685f0501abda12d216f5821fc848b6519958e8628ee2','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383']):
 assert hashlib.sha256(f.read_bytes()).hexdigest()==h
bank={}
for row in files[0].read_text().splitlines():
 t0,o,h,l,c,v,n=row.split(',')
 t0=int(t0); assert t0<1640995200 and t0%3600==0 and t0 not in bank
 o,h,l,c=np.log([float(a) for a in (o,h,l,c)])
 assert l<=min(o,c)<=max(o,c)<=h and float(v)>=0 and int(n)>0
 bank[t0]=(np.sign(c-o),int(n))
z=np.load(files[1]);t=z['t'];assert max(t)<1640995200 and np.all(np.diff(t)>0)
o=t-86400;y=z['y'].astype(bool);p=z['additive'];s=z['prior'];B=p>s
M=o.astype('datetime64[s]').astype('datetime64[M]')
off=logit(np.clip(p,1e-8,1-1e-8))
idx=[]; X=[]
for i,d in enumerate(o):
 k=list(range(d-24*3600,d,3600))
 if any(j not in bank for j in k):continue
 X.append([bank[j] for j in k]);idx.append(i)
I=np.array(idx);X=np.array(X)

def hit(x,k):
 s=0
 for i,a in enumerate(x,1):
  s+=a
  if abs(s)==k:return i,int(np.sign(s))
 return 0,0
F=[]; VETO=[]
for x in X[:,:,0]:
 k,d=hit(x,3);q=x[:k].tolist()
 F.append(d)
 VETO.append(bool(d and any(hit(q[:j]+q[j+1:],2)[1]!=d for j,a in enumerate(q) if a)))
F=np.asarray(F); VETO=np.asarray(VETO)
def score(w,q,u=None):
 a=q!=B; f=w&a&(q==y);h=w&a&(q!=y)
 Z=np.array([[sum((f|h)&m&(y==c)&f)-sum(h&m&(y==c)) for c in (0,1)]+[sum(m&(y==c)) for c in (0,1)] for k in np.unique(M[w]) for m in [w&(M==k)]])
 rng=np.random.default_rng(42); R=Z[rng.integers(0,len(Z),(4096,len(Z)))].sum(1); ok=np.all(R[:,2:]>0,axis=1)
 return dict(ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),repairs=int(f.sum()),harms=int(h.sum()),n=int(w.sum()),q05_delta_pp=float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),0.05)),brier=float(np.square(u[w]-y[w]).mean()) if u is not None else None)

out={}
for name,lo,cut in [('long',1483228800,1577836800),('near',1577836800,1609459200)]:
 tr=(t[I]<cut)&(o[I]>=lo); te=o[I]>=cut
 A=F.astype(float)
 Z=(A-A[tr].mean())/A[tr].std()
 V=Z[tr,None];Y=y[I][tr];P=off[I][tr]
 def loss(c):
  l=P+V@c
  return float(np.mean(np.logaddexp(0,l)-Y*l)+.03*(c@c)),V.T@(expit(l)-Y)/len(Y)+.06*c
 f=minimize(loss,np.zeros(1),method='BFGS',jac=True,tol=1e-8);assert f.success or np.linalg.norm(f.jac)<1e-6
 raw=p.copy();raw[I[te]]=expit(off[I][te]+Z[te]*f.x[0])
 fil=raw.copy();fil[I[te&VETO]]=p[I[te&VETO]]
 a=raw>s; b=fil>s
 out[name]={'train':int(sum(tr))}
 for yr,aa,bb in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
  if aa<cut:continue
  w=(o>=aa)&(o<bb); d=w&(a!=B); removed=w&(a!=b)
  assert np.all(~removed|d)
  weight=np.where(y,50/sum(w&y),50/sum(w&~y))*np.where(a==y,-1,1)
  group=[np.flatnonzero(d&(M==u)&(B==v)) for u in np.unique(M[w]) for v in (0,1)]
  group=[(g,int(removed[g].sum())) for g in group if removed[g].any()]
  rg=np.random.default_rng(42)
  null=[sum(float(weight[rg.choice(g,n,replace=False)].sum()) for g,n in group) for _ in range(1024)]
  out[name][yr]=dict(base=score(w,B,p),raw=score(w,a,raw),veto=score(w,b,fil),covered=int(sum(w[I])),emitted=int(sum(w[I]&(F!=0))),veto_states=int(sum(w[I]&VETO)),cancelled=int(sum(removed)),delta_veto_vs_raw=float(weight[removed].sum()),placebo=list(np.quantile(null,[.05,.5,.95])))
print(json.dumps(out))
