from pathlib import Path
import sys,hashlib,json
from datetime import datetime
import numpy as np
import openpyxl
from scipy.special import expit
from scipy.optimize import minimize
source=Path(sys.argv[1])
rows=json.loads(source.read_text())
assert len(rows)==4309 and rows[0][0]=='2004-11-18' and rows[-1][0]=='2021-12-31'
dates=np.array([v[0] for v in rows],dtype='datetime64[D]'); prices=np.array([v[1] for v in rows])
assert np.all(np.diff(dates)>np.timedelta64(0,'D')) and np.all(prices>0)
pr=np.log(np.asarray(prices));r=np.diff(pr)
# Origin at the last of ten fully observed returns.
origin=np.arange(10,len(pr)-1)
ok=np.diff(dates).astype(int);origin=origin[np.all(ok[origin[:,None]-np.arange(10,-1,-1)]<=5,axis=1)]
R=r[origin[:,None]-np.arange(10,0,-1)]
y=r[origin]>0
o=dates[origin];t=dates[origin+1];M=o.astype('datetime64[M]')
U=np.column_stack([R[:,-1],R[:,-3:].sum(1),R.sum(1),R.std(1)])
def process(w):
 h=[0];last={0:0};out=[None,None]
 for i,v in enumerate(w,1):
  x=h[-1]+v;h.append(x)
  if x in last:
   j=last[x]; mid=[z-x for z in h[j+1:i]]
   if mid:
    area=sum(mid); A=int(area>0)-int(area<0); close=int(v>0)-int(v<0)
    if out[1] is None:out[1]=(A,close,0,i)
    nonzero=[z for z in mid if z]
    if min(mid)<0<max(mid) and out[0] is None:
     jump=next(z for z in nonzero[1:] if z*nonzero[0]<0)
     out[0]=(A,close,int(jump>0)-int(jump<0),i)
  last[x]=i
 return [r if r is not None else (0,0,0,0) for r in out]
assert process([-1,2,1,-2])[0]==(1,-1,1,4)
assert process([-1,1,1,-1])[0][3]==0

def fit(F,tr):
 mu=F[tr].mean(0);sd=F[tr].std(0);sd[sd==0]=1
 A=np.c_[np.ones(len(F)),(F-mu)/sd]; Z=A[tr];Y=y[tr];w=np.where(Y,.5/Y.mean(),.5/(1-Y.mean()))
 def calc(c):
  l=Z@c; C=c.copy();C[0]=0
  return np.mean(w*(np.logaddexp(0,l)-Y*l))+.03*(C@C),Z.T@(w*(expit(l)-Y))/len(Y)+.06*C
 f=minimize(calc,np.zeros(A.shape[1]),method='BFGS',jac=True,tol=1e-8);assert f.success or np.linalg.norm(f.jac)<1e-6
 return expit(A@f.x)
def score(w,p,base):
 z=p>.5
 x=(z==y).astype(int)-(base==y).astype(int)
 def v(a):
  return [x[a&(y==c)].sum() for c in (0,1)]+[sum(a&(y==c)) for c in (0,1)]
 N=np.array([v(w&(M==k)) for k in np.unique(M[w])]);g=np.random.default_rng(42);g=N[g.integers(len(N),size=(4096,len(N)))].sum(1);g=g[np.all(g[:,2:]>0,axis=1)]
 return dict(n=int(w.sum()),ba=float(np.mean([np.mean((z==y)[w&(y==k)]) for k in (0,1)])),brier=float(np.square(p[w]-y[w]).mean()) if np.min(p)>0 and np.max(p)<1 else None,repairs=int(sum(w&(x>0))),harms=int(sum(w&(x<0))),q05=float(np.quantile(50*np.sum(g[:,:2]/g[:,2:],axis=1),.05)))
train=[(o>=np.datetime64(lo))&(t<np.datetime64(hi)) for lo,hi in [('2005','2009'),('2010','2014')]]
n=min(sum(t0) for t0 in train)
for i,t0 in enumerate(train):
    train[i]=np.isin(np.arange(len(y)),np.flatnonzero(t0)[-n:])
V=R[:,-8:]
def model(tr):
    W=np.sign(V).astype(int)*(1+(abs(V)>np.median(abs(V[tr]))))
    Z=np.array([process(w) for w in W.tolist()])
    return {k:fit(v,tr) for k,v in dict(base=U,strict=np.c_[U,Z[:,0,0]],first=np.c_[U,Z[:,1,0]]).items()}
a,b,c=[model(t0) for t0 in (*train,train[0]|train[1])]
out={}
for lbl,lo,hi in [('2014-18','2014','2019'),('2019-21','2019','2022')]:
 m=(o>=np.datetime64(lo))&(t<np.datetime64(hi));out[lbl]={}
 for k in a:
    av=(a[k]+b[k])/2; p=c[k]; switch=p>.5
    R0=score(m,p,av>.5);M0=score(m,av,av>.5)
    C=[np.flatnonzero(m&(M==j)) for j in np.unique(M[m])]
    idx=np.random.default_rng(42).integers(len(C),size=(4096,len(C)))
    d=((p>.5)==y).astype(int)-((av>.5)==y).astype(int)
    N=np.stack([np.bincount(y[t].astype(int),minlength=2) for t in C])
    W=np.stack([np.bincount(y[t].astype(int),weights=d[t],minlength=2) for t in C])
    v=50*(W[idx].sum(1)/N[idx].sum(1)).sum(1)
    out[lbl][k]=dict(pool=R0,mean=M0,CIpp=np.quantile(v,[.025,.975]).tolist(),old=score(m,a[k],av>.5)['ba'],second=score(m,b[k],av>.5)['ba'])
assert abs(out['2019-21']['base']['old']-.5167020803478777)<1e-12
assert abs(out['2014-18']['base']['second']-.5112048930902315)<1e-12
print(json.dumps(dict(n_short=int(n),n_pool=int(sum(train[0]|train[1])),pre2022_sha=hashlib.sha256(source.read_bytes()).hexdigest(),results=out),indent=2))

