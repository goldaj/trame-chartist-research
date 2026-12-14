import sys,json,hashlib
from pathlib import Path
from collections import deque
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import minimize
B0,E0,P0=map(Path,sys.argv[1:])
def pin(f,h):assert hashlib.sha256(f.read_bytes()).hexdigest()==h
def read(f,h):
 pin(f,h); out={}
 for row in f.read_text().splitlines():
  k,o,h,l,c,v,n=row.split(','); k=int(k)
  assert k<1640995200 and k%3600==0 and k not in out
  o,h,l,c=map(float,(o,h,l,c)); assert l<=min(o,c)<=max(o,c)<=h and int(n)>0 and float(v)>=0
  out[k]=int(c>o)-int(c<o)
 return out
btc=read(B0,'ecf2d49b2de59bf6fa53685f0501abda12d216f5821fc848b6519958e8628ee2')
eth=read(E0,'ab55abf2dda752d2f94943d5ed4aa1c329cf87247e53770176f80d5bf932b734')
pin(P0,'2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383')
z=np.load(P0);t=z['t'];assert max(t)<1640995200 and np.all(np.diff(t)>0)
o=t-86400;y=z['y'].astype(bool);p=z['additive'];s=z['prior'];B=p>s
M=o.astype('datetime64[s]').astype('datetime64[M]')
off=logit(np.clip(p,1e-8,1-1e-8))
def parse(x,y):
 q={(sg,c):deque() for sg in (-1,1) for c in (0,1)}
 last={-1:0,1:0}
 for t,(a,b) in enumerate(zip(x,y),1):
  for c,v in enumerate((a,b)):
   if v:q[v,c].append(t)
  for sg in (-1,1):
   p,r=q[sg,0],q[sg,1]
   if p and r:
    u,v=p.popleft(),r.popleft()
    if u!=v:last[sg]=1 if u<v else -1
  if last[1]*last[-1]==-1:
   f,g=x[:t].index(1),y[:t].index(1)
   return t,last[1],int(g>f)-int(g<f)
 return 0,0,0

I=[];F=[]; closed=[]
for i,d in enumerate(o):
 k=list(range(d-24*3600,d,3600))
 if any(j not in btc or j not in eth for j in k):continue
 x,y1=[btc[j] for j in k],[eth[j] for j in k]
 ti,f,g=parse(x,y1)
 pt,fp,_=parse(x,y1[1::-1]+y1[2:])
 I.append(i);F.append([f,g,fp]);closed.append([ti,pt])
I=np.array(I);F=np.array(F);closed=np.array(closed)
def score(w,q,u=None):
 a=q!=B; f=w&a&(q==y);h=w&a&(q!=y)
 Z=np.array([[sum((f|h)&m&(y==c)&f)-sum(h&m&(y==c)) for c in (0,1)]+[sum(m&(y==c)) for c in (0,1)] for k in np.unique(M[w]) for m in [w&(M==k)]])
 rng=np.random.default_rng(42); R=Z[rng.integers(0,len(Z),(4096,len(Z)))].sum(1); ok=np.all(R[:,2:]>0,axis=1)
 return dict(ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),repairs=int(f.sum()),harms=int(h.sum()),n=int(w.sum()),q05_delta_pp=float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),0.05)),brier=float(np.square(u[w]-y[w]).mean()) if u is not None else None)
out={}
for name,lo,cut in [('long',1483228800,1577836800),('near',1577836800,1609459200)]:
 tr=(t[I]<cut)&(o[I]>=lo); te=o[I]>=cut
 u={};q={}
 for j,k in enumerate(['fifo','first','perm']):
  A=F[:,j:j+1]; Z=(A-A[tr].mean(0))/A[tr].std(0)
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
  out[name][yr]|={'base':score(w,B,p),'covered':int(sum(w[I])),'emissions':[int(sum(F[w[I],i]!=0)) for i in range(3)],'front_time_changed':int(sum(w[I]&(closed[:,0]!=closed[:,1]))),'fifo_first_disagreements':int(sum(w&(q['fifo']!=q['first'])))}
print(json.dumps(out))

