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
 k=list(range(d-24*3600,d,3600))
 if any(j not in n or j not in e or j not in b for j in k):continue
 A=np.array([b[j] for j in k]); fields=[]
 for J in [[(0,8),(8,16),(16,24)],[(8,16),(12,20),(16,24)],[(8,12),(12,16),(16,24)]]:
  sums=np.array([A[l:r].sum() for l,r in J]); d0=np.where(np.abs(sums)>.0001,np.sign(sums),0)
  V=max(sum(d0==1),sum(d0==-1)); q0=np.sign(d0.sum()) if V>=2 else 0
  union=sorted(set(j for l,r in J for j in range(l,r)))
  fields.append([q0,A[union].sum(),V/3])
 fields.append([0,A[8:].sum(),0]); X.append(fields);idx.append(i)
I=np.array(idx);X=np.array(X)
def score(w,q,u=None):
 a=q!=B; f=w&a&(q==y);h=w&a&(q!=y)
 Z=np.array([[sum((f|h)&m&(y==c)&f)-sum(h&m&(y==c)) for c in (0,1)]+[sum(m&(y==c)) for c in (0,1)] for k in np.unique(M[w]) for m in [w&(M==k)]])
 rng=np.random.default_rng(42); R=Z[rng.integers(0,len(Z),(4096,len(Z)))].sum(1); ok=np.all(R[:,2:]>0,axis=1)
 return dict(ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),repairs=int(f.sum()),harms=int(h.sum()),n=int(w.sum()),q05_delta_pp=float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),0.05)),brier=float(np.square(u[w]-y[w]).mean()) if u is not None else None)
out={}
for name,lo,cut in [('long',1483228800,1577836800)]:
 tr=(t[I]<cut)&(o[I]>=lo); te=o[I]>=cut
 u={};q={}
 for j,k in enumerate(['disjoint24','overlap16','disjoint16','union16']):
  A=X[:,j]; sd=A[tr].std(0); k0=sd>1e-12; Z=(A[:,k0]-A[tr][:,k0].mean(0))/sd[k0]
  V=Z[tr];Y=y[I][tr];P=off[I][tr]
  def loss(c):
   l=P+V@c
   return float(np.mean(np.logaddexp(0,l)-Y*l)+.03*(c@c)),V.T@(expit(l)-Y)/len(Y)+.06*c
  f=minimize(loss,np.zeros(V.shape[1]),method='BFGS',jac=True,tol=1e-8);assert f.success or np.linalg.norm(f.jac)<1e-6
  u[k]=p.copy();u[k][I[te]]=expit(off[I][te]+Z[te]@f.x);q[k]=u[k]>s
 out[name]={'train':int(sum(tr))}
 for yr,a,b0 in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
  if a<cut:continue
  w=(o>=a)&(o<b0)&np.isin(np.arange(len(o)),I)
  d=w[I]; err=(B!=y)[I]; months=M[I]
  repaired=(q['union16'][I]==y[I])&err
  out[name][yr]={}
  for j,key in enumerate(['disjoint24','overlap16','disjoint16']):
   z=X[:,j]; sign=(z[:,0]*z[:,1]<0)&(np.abs(z[:,1])>.0001)
   bins=np.searchsorted(np.quantile(np.abs(z[tr,1]),[.2,.4,.6,.8]),np.abs(z[:,1]),side='right')
   Y=[err,err&~repaired]
   rng=np.random.default_rng(42)
   sim=[np.zeros(2048,dtype=int) for _ in Y]
   for m in np.unique(months[d]):
    for c in (0,1):
     for b in range(5):
      W=d&(months==m)&(B[I]==c)&(bins==b);k=int(sum(W&sign))
      for ii,ok in enumerate(Y):
       n1=int(sum(ok&W));n0=int(sum((~ok)&W))
       if k:sim[ii]+=rng.hypergeometric(n1,n0,k,2048)
   out[name][yr][key]=dict(n=int(sum(d)),active=int(sum(d&sign)),counts=[int(sum(d&sign&t0)) for t0 in Y],placebos=[np.quantile(v,[.05,.5,.95]).tolist() for v in sim],oracle_weighted=100*np.mean([np.mean(((B[I]==y[I])|sign|repaired)[d&(y[I]==c)]) for c in (0,1)]))
print(json.dumps(out))
