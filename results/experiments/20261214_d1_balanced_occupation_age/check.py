from itertools import accumulate
from pathlib import Path
from collections import Counter
import csv,sys,json,hashlib
import numpy as np
x,p=map(Path,sys.argv[1:])
for f,h in [(x,'ecf2d49b2de59bf6fa53685f0501abda12d216f5821fc848b6519958e8628ee2'),(p,'2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383')]:
 assert hashlib.sha256(f.read_bytes()).hexdigest()==h
bank={}
for t,o,h,l,c,v,n in csv.reader(x.open()):
 t=int(t);assert t not in bank and t%3600==0 and t<1640995200
 bank[t]=(float(o),float(c))
T=np.load(p)['t'];assert (T<1640995200).all()
O=T-86400;assert (O%86400==0).all()
raw=bank;bank={t:np.log(raw[t+7200][1]/q[0]) for t,q in raw.items() if t%10800==0 and t+3600 in raw and t+7200 in raw}
train=[abs(v) for t,v in bank.items() if 1483228800<=t and t+10800<1577836800 and v]
med=np.median(train)
sign=lambda x:int(x>0)-int(x<0)
def close(w,rule):
 u=v=0
 for i,x in enumerate(accumulate(w),1):
  u+=x>0;v+=x<0
  if x!=0:continue
  if (u==v and u>0) if rule=='strict' else (u>0 and v>0) if rule=='two' else u+v>0:
   p=list(accumulate(w[:i]));return i,sign(sum(p)),sign(max(p)+min(p))
 return 0,0,0
from scipy.special import expit,logit
from scipy.optimize import minimize
bits={}
for origin in range(int(min(O))-14*86400,int(max(O))+1,86400):
 keys=list(range(origin-24*3600,origin-3*3600,3*3600));assert len(keys)==7 and keys[-1]+6*3600==origin
 if any(k not in bank for k in keys):continue
 w=[sign(bank[k])*(1+int(abs(bank[k])>med)) for k in keys]
 bits[origin]=[int(close(w,k)[0]>0) for k in ('strict','two','simple')]
F=np.full((len(O),3),np.nan)
for i,o in enumerate(O):
 seq=[bits.get(o-k*86400) for k in range(14)]
 if any(j is None for j in seq):continue
 X=np.asarray(seq)
 F[i]=np.min(np.where(X,np.arange(14)[:,None],14),axis=0)
valid=np.isfinite(F).all(1);m=(O>=1609459200);tr=valid&(O>=1577836800)&(T<1609459200)
Z0=np.load(p);y=Z0['y'].astype(bool);p0=Z0['additive'];s=Z0['prior'];B=p0>s;offset=logit(np.clip(p0,1e-8,1-1e-8))
months=O.astype('datetime64[s]').astype('datetime64[M]')
def ba(q):return 100*np.mean([np.mean((q==y)[m&(y==k)]) for k in (0,1)])
out=dict(base=ba(B),train=int(sum(tr)),mon=int(sum(m)),covered=int(sum(valid&m)))
for c,key in enumerate(('balanced','both_sides','simple')):
 f0=np.log1p(F[:,c]);X=(f0-f0[tr].mean())/f0[tr].std();U=X[tr];Y=y[tr];L=offset[tr]
 def loss(x):
  d=L+U*x[0]
  return float(np.mean(np.logaddexp(0,d)-Y*d)+.03*x@x),np.array([np.mean(U*(expit(d)-Y))+.06*x[0]])
 f=minimize(loss,[0],method='BFGS',jac=True,tol=1e-8);assert f.success or np.linalg.norm(f.jac)<1e-7
 pp=p0.copy();ok=m&valid;pp[ok]=expit(offset[ok]+X[ok]*f.x[0])
 q=pp>s;assert np.array_equal(q[~ok],B[~ok])
 R=(q!=B)&(q==y)&m;H=(q!=B)&(q!=y)&m
 V=np.array([[sum(j&R&(y==k))-sum(j&H&(y==k)) for k in (0,1)]+[sum(j&(y==k)) for k in (0,1)] for d0 in np.unique(months[m]) for j in [m&(months==d0)]])
 boot=V[np.random.default_rng(42).integers(0,len(V),(4096,len(V)))].sum(1);boot=boot[(boot[:,2:]>0).all(1)]
 out[key]=dict(ba=ba(q),repairs=int(sum(R)),harms=int(sum(H)),q05=float(np.quantile(50*(boot[:,:2]/boot[:,2:]).sum(1),.05)),censored=int(sum(F[ok,c]==14)),brier=float(np.square(pp[m]-y[m]).mean()))
print(json.dumps(out))
