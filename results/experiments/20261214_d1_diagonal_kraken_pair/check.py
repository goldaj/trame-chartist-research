import sys,json,hashlib
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import minimize
from scipy.stats import rankdata
files=[Path(a) for a in sys.argv[1:3]]
assert len(files)==2
for f,h in zip(files,['ecf2d49b2de59bf6fa53685f0501abda12d216f5821fc848b6519958e8628ee2','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383']):
 assert hashlib.sha256(f.read_bytes()).hexdigest()==h
bank={}
for row in files[0].read_text().splitlines():
 t0,o,h,l,c,v,n=row.split(',')
 t0=int(t0); assert t0<1640995200 and t0%3600==0 and t0 not in bank
 o,h,l,c=np.log([float(a) for a in (o,h,l,c)])
 assert l<=min(o,c)<=max(o,c)<=h and float(v)>=0 and int(n)>0
 bank[t0]=(o,c)
ef=Path(sys.argv[3])
assert hashlib.sha256(ef.read_bytes()).hexdigest()=='ab55abf2dda752d2f94943d5ed4aa1c329cf87247e53770176f80d5bf932b734'
eth={}
for row in ef.read_text().splitlines():
 t0,o,h,l,c,v,n=row.split(',')
 t0=int(t0);assert t0%3600==0 and t0<1640995200 and t0 not in eth
 eth[t0]=(float(o),float(c))
z=np.load(files[1]);t=z['t'];assert max(t)<1640995200 and np.all(np.diff(t)>0)
o=t-86400;assert np.all(o%86400==0);y=z['y'].astype(bool);p=z['additive'];s=z['prior'];B=p>s
M=o.astype('datetime64[s]').astype('datetime64[M]')
off=logit(np.clip(p,1e-8,1-1e-8))
idx=[]; X=[]
for i,d in enumerate(o):
 k=list(range(d-24*3600,d-4*3600,3600))
 if any(j not in bank or j not in eth for j in k):continue
 assert max(k)+5*3600<=d
 X.append([(int(np.sign(bank[k[j+3]][1]-bank[k[j]][0])),int(np.sign(eth[k[j+3]][1]-eth[k[j]][0]))) for j in range(0,20,4)]);idx.append(i)
I=np.array(idx);X=np.array(X)
def process(w,rule):
 d=area=qa=qb=sa=sb=0;seen=False
 for t,(a,b) in enumerate(w,1):
  d+=a-b;sa+=a;sb+=b
  if not seen and d:seen=True
  if not seen:continue
  area+=d;qa+=a!=0;qb+=b!=0
  if not d and (rule=='simple' or (qa>0 and qb>0)):
   return (np.sign(b-a if rule=='terminal' else sa+sb if rule=='sum' else area),t,1)
  if not d and rule!='simple':area=qa=qb=0;seen=False
 return (0,0,0)
labels=['strict','terminal','sum','simple']
def score(w,q,u=None):
 a=q!=B; f=w&a&(q==y);h=w&a&(q!=y)
 Z=np.array([[sum((f|h)&m&(y==c)&f)-sum(h&m&(y==c)) for c in (0,1)]+[sum(m&(y==c)) for c in (0,1)] for k in np.unique(M[w]) for m in [w&(M==k)]])
 rng=np.random.default_rng(42); R=Z[rng.integers(0,len(Z),(4096,len(Z)))].sum(1); ok=np.all(R[:,2:]>0,axis=1)
 return dict(ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),repairs=int(f.sum()),harms=int(h.sum()),n=int(w.sum()),q05_delta_pp=float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),0.05)),brier=float(np.square(u[w]-y[w]).mean()) if u is not None else None)
out={}
for name,lo,cut in [('long',1483228800,1577836800),('near',1577836800,1609459200)]:
 tr=(t[I]<cut)&(o[I]>=lo); te=o[I]>=cut

 W=X.tolist()
 R=np.array([[process(w,j) for j in labels] for w in W])
 assert np.array_equal(R[:,0,1:],R[:,1,1:])
 F=R[:,:,0]
 u={};q={}
 for j,k in enumerate(labels):
  A=F[:,j:j+1]; sd=A[tr].std(0); Z=np.divide(A-A[tr].mean(0),sd,out=np.zeros_like(A,dtype=float),where=sd>0)
  V=Z[tr];Y=y[I][tr];P=off[I][tr]
  def loss(c):
   l=P+V@c
   return float(np.mean(np.logaddexp(0,l)-Y*l)+.03*(c@c)),V.T@(expit(l)-Y)/len(Y)+.06*c
  f=minimize(loss,np.zeros(1),method='BFGS',jac=True,tol=1e-8);assert f.success or np.linalg.norm(f.jac)<1e-6
  u[k]=p.copy();u[k][I[te]]=expit(off[I][te]+Z[te]@f.x);q[k]=u[k]>s
 out[name]={'train':int(sum(tr))}
 for yr,a,b0 in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
  if a<cut:continue
  w=(o>=a)&(o<b0)
  out[name][yr]={k:score(w,v,u.get(k)) for k,v in q.items()}
  out[name][yr]|={'base':score(w,B,p),'covered':int(sum(w[I])),'emitted_duration_count':R[w[I],:,1:].sum(0).astype(int).tolist(),'strict_terminal_disagreements':int(sum(w&(q['strict']!=q['terminal']))),'strict_terminal_token_differences':int(sum(w[I]&(F[:,0]!=F[:,1]))),'strict_simple_front_differences':int(sum(w[I]&(R[:,0,1]!=R[:,3,1])))}
print(json.dumps(out))

