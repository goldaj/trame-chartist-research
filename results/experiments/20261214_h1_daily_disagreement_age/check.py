import sys,json,hashlib
from pathlib import Path
import numpy as np
from scipy.special import logit,expit
from scipy.optimize import minimize
a,d=map(Path,sys.argv[1:])
for p,h in [(a,'ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'),(d,'2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383')]:
 assert hashlib.sha256(p.read_bytes()).hexdigest()==h
z=np.load(a);t=z['t'];assert (t<1640995200).all() and (t%3600==0).all()
O=t-3600;p=z['cut'];s=z['prior'];B=p>s;y=z['y'].astype(bool);l=logit(np.clip(p,1e-8,1-1e-8))
v=np.load(d);td=v['t'];od=td-86400;assert (td<1640995200).all() and (td%86400==0).all()
lookup={j:1 if a>b else -1 for j,a,b in zip(od,v['additive'],v['prior'])}
stamp=(O-3600)//86400*86400
assert (stamp<=O-3600).all()
A=np.array([lookup.get(q,0) for q in stamp]);P=np.array([lookup.get(q-86400,0) for q in stamp])
valid=(A!=0)&(P!=0);opp=valid&((A>0)!=B);old=valid&((P>0)!=B)
def runs(mask):
 out=np.zeros(len(O))
 for j in np.flatnonzero(mask):
  out[j]=1
  if j>0 and O[j]-O[j-1]==3600 and stamp[j]==stamp[j-1]:out[j]+=out[j-1]
 return out
assert np.all(runs(opp)[~opp]==0)
age=(O-stamp)//3600
features={'run':A*np.log1p(runs(opp)),'flat':A*opp,'calendar':A*opp*np.log1p(age),'lagged':P*np.log1p(runs(old))}
assert np.all(features['run'][~opp]==0)
train=valid&(O>=1577836800)&(t<1609459200);test=O>=1609459200
M=O.astype('datetime64[s]').astype('datetime64[M]')
score=lambda q:float(100*np.mean([np.mean((q==y)[test&(y==c)]) for c in (0,1)]))
out={'base':score(B),'train':int(sum(train)),'test':int(sum(test)),'covered':int(sum(test&valid))}
for k,F in features.items():
 X=F/np.sqrt(np.mean(np.square(F[train])));U=X[train];Y=y[train];L=l[train]
 def loss(x):
  d=L+U*x[0]
  return float(np.mean(np.logaddexp(0,d)-Y*d)+.03*x@x),np.array([np.mean(U*(expit(d)-Y))+.06*x[0]])
 f=minimize(loss,[0],method='BFGS',jac=True,tol=1e-8);assert f.success or np.linalg.norm(f.jac)<1e-7
 pp=p.copy();a0=test&valid&(F!=0);pp[a0]=expit(l[a0]+X[a0]*f.x[0])
 q=pp>s;assert np.array_equal(q[~a0],B[~a0])
 fix=test&(q!=B)&(q==y);harm=test&(q!=B)&(q!=y)
 Z=np.array([[sum(m&fix&(y==c))-sum(m&harm&(y==c)) for c in (0,1)]+[sum(m&(y==c)) for c in (0,1)] for k0 in np.unique(M[test]) for m in [test&(M==k0)]])
 boot=Z[np.random.default_rng(42).integers(0,len(Z),(4096,len(Z)))].sum(1);boot=boot[(boot[:,2:]>0).all(1)]
 out[k]=dict(ba=score(q),support=int(sum(a0)),r=int(sum(fix)),h=int(sum(harm)),q05=float(np.quantile(50*(boot[:,:2]/boot[:,2:]).sum(1),.05)),brier=float(np.square(pp[test]-y[test]).mean()))
print(json.dumps(out))
