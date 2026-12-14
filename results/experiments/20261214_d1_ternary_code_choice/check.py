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
 bank[t0]=(np.sign(c-o),abs(c-o))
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
from itertools import accumulate
from fractions import Fraction
def process(x):
 H=[0]*3; M=[[0]*3 for _ in range(3)]; rep=0; a=b=Fraction(1)
 def winners(v):return {j for j in range(3) if v[j]==max(v)}
 def avg(k):return (sum(k)-len(k))/len(k)
 for t,j in enumerate(map(int,x)):
  b*=Fraction(H[j]+1,t+3); H[j]+=1
  if t==0:a=Fraction(1,3);continue
  p=int(x[t-1]);a*=Fraction(M[p][j]+1,sum(M[p])+3);M[p][j]+=1
  rep+=int(p==j)
  if a>=2*b:
   m=winners(M[j]); r=winners([2*(rep+1) if z==j else t-rep+2 for z in range(3)]); h=winners(H)
   return avg(m),avg(r),avg(h),1,int(not(m&r)),int(not(m&h)),int(len(m)>1)
 return 0,0,0,0,0,0,0
def score(w,q,u=None):
 a=q!=B; f=w&a&(q==y);h=w&a&(q!=y)
 Z=np.array([[sum((f|h)&m&(y==c)&f)-sum(h&m&(y==c)) for c in (0,1)]+[sum(m&(y==c)) for c in (0,1)] for k in np.unique(M[w]) for m in [w&(M==k)]])
 rng=np.random.default_rng(42); R=Z[rng.integers(0,len(Z),(4096,len(Z)))].sum(1); ok=np.all(R[:,2:]>0,axis=1)
 return dict(ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),repairs=int(f.sum()),harms=int(h.sum()),n=int(w.sum()),q05_delta_pp=float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),0.05)),brier=float(np.square(u[w]-y[w]).mean()) if u is not None else None)
out={}
for name,lo,cut in [('long',1483228800,1577836800),('near',1577836800,1609459200)]:
 tr=(t[I]<cut)&(o[I]>=lo); te=o[I]>=cut
 threshold=np.quantile([v[1] for j,v in bank.items() if lo<=j and j+3600<cut],.25)
 F=np.array([process(x) for x in (1+X[:,:,0]*(X[:,:,1]>threshold))])
 u={};q={}
 for j,k in enumerate(['markov','repeat','hist','emit']):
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
  out[name][yr]|={'base':score(w,B,p),'covered':int(sum(w[I])),'emissions':[int(sum(F[w[I],i]!=0)) for i in range(7)],'decision_disagrees_repeat':int(sum(w&(q['markov']!=q['repeat'])))}
print(json.dumps(out))

