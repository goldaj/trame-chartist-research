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
 A=np.array([b[j] for j in k]); X.append(A.reshape(6,4).sum(1));idx.append(i)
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
 U=np.quantile(np.abs(X[tr]).ravel(),[.25,.5,.75])
 idx0=np.searchsorted(U,np.abs(X),side='right')
 edge=np.r_[0,U,np.inf]
 L0=edge[idx0]; H0=edge[idx0+1]
 L=np.where(X>0,L0,np.where(X<0,-H0,0)).sum(1)
 H=np.where(X>0,H0,np.where(X<0,-L0,0)).sum(1)
 actual=X.sum(1)
 C=np.where(L>0,1,np.where(H<0,-1,0))
 assert np.all((C==0)|(C==np.sign(actual)))
 votes=np.sign(X.reshape(-1,3,2).sum(2))
 agreement=np.maximum(sum((votes==1).T),sum((votes==-1).T))/3
 vote=np.sign(votes.sum(1))
 active=C!=0
 quant=1-np.mean(active[tr]); fixed=np.abs(actual)>np.quantile(np.abs(actual[tr]),quant)
 rel=np.zeros(len(I),bool); eligible=np.zeros(len(I),bool)
 O=o[I]
 for i,tt in enumerate(O):
  j=np.searchsorted(O,tt-60*86400)
  if i-j<45:continue
  eligible[i]=True; rel[i]=abs(actual[i])>np.quantile(np.abs(actual[j:i]),quant)
 arms={'certificate':active,'fixed':fixed,'rolling':rel,'full':np.ones(len(I),bool)}
 train=tr&active&eligible
 A=actual[:,None]; Z=(A-A[train].mean(0))/A[train].std(0)
 V=Z[train];Y=y[I][train];P=off[I][train]
 def loss(c):
  l=P+V@c
  return float(np.mean(np.logaddexp(0,l)-Y*l)+.03*(c@c)),V.T@(expit(l)-Y)/len(Y)+.06*c
 f=minimize(loss,np.zeros(1),method='BFGS',jac=True,tol=1e-8);assert f.success or np.linalg.norm(f.jac)<1e-6
 F=p.copy();F[I[te&eligible]]=expit(off[I][te&eligible]+Z[te&eligible]@f.x)
 for k,act in arms.items():
  monitor=te&act&eligible
  u[k]=p.copy();u[k][I[monitor]]=F[I[monitor]];q[k]=u[k]>s
 out[name]={'train':int(sum(tr))}
 for yr,a,b0 in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
  if a<cut:continue
  w=(o>=a)&(o<b0)&np.isin(np.arange(len(o)),I[eligible])
  out[name][yr]={k:score(w,v,u.get(k)) for k,v in q.items()}
  M0=M[I]; d=w[I]; y0=y[I]; baseline=B[I]; cf=(F>s)[I]
  weight=np.where(y0,.5/sum(d&y0),.5/sum(d&~y0))
  diff=100*weight*((cf==y0).astype(int)-(baseline==y0).astype(int))
  binned=np.searchsorted(np.quantile(np.abs(actual[tr]),[1/3,2/3]),np.abs(actual),side='right')
  rng=np.random.default_rng(42); null=np.zeros(4096); movable=0
  for mo in np.unique(M0[d]):
   for cl in (False,True):
    for k in range(3):
     S=d&(M0==mo)&(baseline==cl)&(binned==k)
     f0=diff[S]; z0=active[S]
     if z0.any() and (~z0).any() and np.any(f0):
      movable+=int(sum(f0!=0))
     for i in range(len(null)):
      null[i]+=sum(f0*rng.permutation(z0))
  value=float(sum(diff[d&active]))
  out[name][yr].update(base=score(w,B,p),masks={k:int(sum(w[I]&a&eligible)) for k,a in arms.items()},certificate_frozen_gain=value,null=np.quantile(null,[.05,.5,.95]).tolist(),upper_rank=float((sum(null>=value-1e-10)+1)/(len(null)+1)),movable=movable)
print(json.dumps(out))
