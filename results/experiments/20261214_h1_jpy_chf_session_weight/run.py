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
f=Path(sys.argv[2]);assert hash(f)=='6d40ee7fa2ab0181ae5a096069dd52688f4769f8c57eeb38c685c6bc3ffb848a'
rows=[];names=('FXCHFCAD','FXJPYCAD','FXUSDCAD')
with f.open() as s:
 for h in s:
  if h.startswith('"date"'):break
 else:raise ValueError('Valet header missing')
 for r in csv.DictReader(s,fieldnames=('d',*names)):
  if not r['d']:continue
  assert '2017-05-01'<=r['d']<'2022-01-01' and all(r[k] for k in names)
  rows.append((r['d'],*[float(r[k]) for k in names]))
dates=[v[0] for v in rows];D=np.diff(np.log([v[1:] for v in rows]),axis=0)
assert len(rows)==1167 and all(a<b for a,b in zip(dates,dates[1:]))
a=D[:,0]-D[:,2];b=D[:,1]-D[:,2];common=(a+b)/2;cross=b-a
dates=dates[1:];tz=ZoneInfo('America/Toronto')
available=np.array([int(datetime.combine(datetime.fromisoformat(j).date()+timedelta(days=1),time(0),tz).timestamp()) for j in dates])
ix=np.searchsorted(available,O,side='right')-1
assert np.all(available[ix[ix>=0]]<=O[ix>=0])
ok=ix>=1
from scipy.special import expit
from scipy.optimize import minimize
fresh=(O-available[np.maximum(ix,0)]<86400)&ok
tr=(t<C)&fresh; ev=O>=C; te=ev&fresh
assert sum(tr)>9000 and sum(te)>16800
def logit(q):q=np.clip(q,1e-10,1-1e-10);return np.log(q/(1-q))
def ba(p,q):return sum(float(np.mean(p[q==c]==c)) for c in (0,1))/2
YY=y[ev]; T=cut[ev]; O0=O[ev]; M=O0.astype('datetime64[s]').astype('datetime64[M]')
groups=[np.flatnonzero(M==j) for j in np.unique(M)]
out=dict(train=int(sum(tr)), train_days=len(np.unique(ix[tr])), test_days=len(np.unique(ix[te])), matched=int(sum(te)),monitor=int(sum(ev)),
 ref_full=ba(T,YY),ref_fresh=ba(cut[te],y[te]),ref_brier=float(np.square(p[ev]-YY).mean()),clocks={})
for lag in [0,1]:
 j=np.maximum(ix-lag,0); assert np.all(available[j[ok]]<=O[ok])
 age=(O-available[np.maximum(ix,0)])/86400-.5
 r=np.column_stack([D[j,2],common[j],cross[j]]); f=np.column_stack([age,r/r[tr].std(axis=0)])
 arms={};preds={}
 for a,k in [('base',[0,1]),('both',[0,1,2,3]),('by_day',[0,1,2,3])]:
  X=f[tr][:,k];u=logit(p[tr]);Y=y[tr]
  w=np.ones(len(Y)); unique,inv,cnts=np.unique(j[tr],return_inverse=True,return_counts=True)
  if a=="by_day":
   w=1./cnts[inv];w/=w.mean()
  def loss(beta):
   l=u+X@beta
   return float(np.mean(w*(np.logaddexp(0,l)-Y*l))+.01*np.square(beta).sum()),(X.T@(w*(expit(l)-Y)))/len(Y)+.02*beta
  fit=minimize(loss,np.zeros(len(k)),method='BFGS',jac=True,tol=1e-8)
  assert fit.success or np.linalg.norm(fit.jac)<1e-6
  prob=p.copy();prob[te]=expit(logit(p[te])+f[te][:,k]@fit.x)
  assert np.array_equal(prob[~te],p[~te]);q=prob[ev]>prior[ev];preds[a]=q
  arms[a]=dict(ba=ba(q,YY),fresh=ba(prob[te]>prior[te],y[te]),brier=float(np.square(prob[ev]-YY).mean()),repair=int(sum((T!=YY)&(q==YY))),harm=int(sum((T==YY)&(q!=YY))),beta=fit.x.tolist())
 rng=np.random.default_rng(141130); dd=[]
 for draw in rng.integers(len(groups),size=(4096,len(groups))):
  i=np.concatenate([groups[g] for g in draw]); z=YY[i]
  w=ba(preds['by_day'][i],z)
  dd.append([w-ba(x[i],z) for x in (T,preds['both'],preds['base'])])
 out['clocks'][lag]=dict(arms=arms,q05=np.quantile(dd,.05,axis=0).tolist(),q95=np.quantile(dd,.95,axis=0).tolist())
print(json.dumps(out))
