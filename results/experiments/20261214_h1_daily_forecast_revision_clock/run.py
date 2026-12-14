import csv, sys, json, hashlib
from pathlib import Path
from datetime import datetime,time,timedelta
from zoneinfo import ZoneInfo
import numpy as np
from sklearn.linear_model import LogisticRegression 
from sklearn.preprocessing import StandardScaler
R=Path(sys.argv[1]); C=1546300800; E=1640995200; H=3600
def hash(f):return hashlib.sha256(f.read_bytes()).hexdigest()
F=R/'exotic54/private_predictions.npz';assert hash(F)=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
z=np.load(F);t=z['t'];assert (t<E).all() and (np.diff(t)>0).all() and (t%H==0).all()
O=t-H; y=z['y'].astype(bool); p=z['cut']; prior=z['prior']; cut=p>prior
from scipy.special import expit
from scipy.optimize import minimize
Q=R/'daily39/private_predictions.npz';assert hash(Q)=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
A=np.load(Q);dt=A['t'];assert (dt<E).all() and (np.diff(dt)>0).all() and (dt%86400==0).all()

day=(O-H)//86400*86400
idx=np.column_stack([np.searchsorted(dt,day+86400-j*86400) for j in (0,1,2)])
idx=np.minimum(idx,len(dt)-1)
ok=(dt[idx]==day[:,None]+86400-np.arange(3)[None,:]*86400).all(1)
assert np.all(day[ok]+H<=O[ok]) and np.all(O[ok]-day[ok]<86400+H)
x=(A['additive']-A['prior'])[idx]
tr=(t<C)&ok;ev=O>=C;te=ev&ok
assert sum(tr)>17000 and sum(te)>26000
def logit(q):q=np.clip(q,1e-10,1-1e-10);return np.log(q/(1-q))
def ba(p,q):return sum(float(np.mean(p[q==c]==c)) for c in (0,1))/2
YY=y[ev]; T=cut[ev]; O0=O[ev];M=O0.astype('datetime64[s]').astype('datetime64[M]')
groups=[np.flatnonzero(M==j) for j in np.unique(M)]
out=dict(train=int(sum(tr)),matched=int(sum(te)),monitor=int(sum(ev)),test_twin_issuances=len(np.unique(day[te])),ref=ba(T,YY),ref_brier=float(np.square(p[ev]-YY).mean()),arms={})
g=(O-day-H)/86400
flip=np.sign(x[:,0])*((x[:,0]>0)!=(x[:,1]>0))
lagflip=np.sign(x[:,1])*((x[:,1]>0)!=(x[:,2]>0))
d=x[:,0]-x[:,1];lag=x[:,1]-x[:,2]
out['flip_issuances']=int(np.unique(day[te&(flip!=0)]).size)
arms={'age':[g-.5],'margin':[g-.5,x[:,0]],'revision':[g-.5,x[:,0],d,flip],'fade':[g-.5,x[:,0],(1-g)*d,(1-g)*flip],'prior_revision':[g-.5,x[:,0],lag,lagflip]}
_,inv,cnt=np.unique(day[tr],return_inverse=True,return_counts=True)
weights=1./cnt[inv];weights/=weights.sum()
preds={}
for name,cols in arms.items():
 W=np.column_stack(cols);W=W/W[tr].std(axis=0); X=W[tr];u=logit(p[tr]);Y=y[tr]
 def loss(beta):
  l=u+X@beta
  return float(weights@(np.logaddexp(0,l)-Y*l)+.01*np.square(beta).sum()),X.T@((expit(l)-Y)*weights)+.02*beta
 fit=minimize(loss,np.zeros(W.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-6
 P1=p.copy();P1[te]=expit(logit(p[te])+W[te]@fit.x)
 assert np.array_equal(P1[~te],p[~te]);q=P1[ev]>prior[ev];preds[name]=q
 out['arms'][name]=dict(ba=ba(q,YY),brier=float(np.square(P1[ev]-YY).mean()),repair=int(sum((T!=YY)&(q==YY))),harm=int(sum((T==YY)&(q!=YY))),beta=fit.x.tolist())
 forname=name
 bb=np.array([[sum((q[i]==c)&(YY[i]==c))-sum((T[i]==c)&(YY[i]==c)) for c in (0,1)]+[sum(YY[i]==c) for c in (0,1)] for i in groups])
 draw=bb[np.random.default_rng(42).integers(0,len(groups),(4096,len(groups)))].sum(1)
 out['arms'][name]['p05_pp']=float(np.quantile(50*(draw[:,:2]/draw[:,2:]).sum(1),.05))
print(json.dumps(out))
