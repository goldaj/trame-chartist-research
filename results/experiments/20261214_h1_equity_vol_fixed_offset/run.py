import csv, sys, json, hashlib
from pathlib import Path
from datetime import datetime,time,timedelta
from zoneinfo import ZoneInfo
import numpy as np
from sklearn.linear_model import LogisticRegression 
from sklearn.preprocessing import StandardScaler
R=Path(sys.argv[1]); C=1577836800; E=1640995200; H=3600
def hash(f):return hashlib.sha256(f.read_bytes()).hexdigest()
F=R/'exotic54/private_predictions.npz';assert hash(F)=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
z=np.load(F);t=z['t'];assert (t<E).all() and (np.diff(t)>0).all() and (t%H==0).all()
O=t-H; y=z['y'].astype(bool); p=z['cut']; prior=z['prior']; cut=p>prior
Q={}
for name,hashv in [
 ('VIX','1e3016ca9fa8cc0e5b51e981d0fabd8ab3bf9e4baab0e810187059c0be0a064d'),
 ('VXN','385c9544f50a7f7d500220e860cc957d377a9119f0cb7247445f648fdb0fd4d7'),
 ('RVX','2d7a8a8b2cfc272d4d37cda3958186b4a79e17dfb55477cb478a2edbc25fa591')]:
 f=Path(sys.argv[2] if name=='VIX' else sys.argv[3])/(name+'_2017_2021.csv'); assert hash(f)==hashv
 with f.open() as s:Q[name]={d:float(v) for d,v in csv.reader(s)}
 assert max(Q[name])<'2022-01-01'
d=sorted(Q['VIX']); valid=np.array([all(j in Q[k] for j in pair for k in Q) for pair in zip(d[:-1],d[1:])]); d=d[1:]
x,xn,xr=[np.diff(np.log([Q[k].get(j,np.nan) for j in (*sorted(Q['VIX']),)])) for k in ('VIX','VXN','RVX')]
tz=ZoneInfo('America/New_York')
available=np.array([int(datetime.combine(datetime.fromisoformat(j).date()+timedelta(days=1),time(0),tz).timestamp()) for j in d])
ix=np.searchsorted(available,O,side='right')-1
assert np.all(available[ix[ix>=0]]<=O[ix>=0])
ok=(ix>=1)&valid[np.maximum(ix,0)]&valid[np.maximum(ix-1,0)]
from scipy.special import expit
from scipy.optimize import minimize
fresh=(O-available[np.maximum(ix,0)]<86400)&ok
tr=(t<C)&fresh; ev=O>=C; te=ev&fresh
assert sum(tr)>16000 and sum(te)>10500 and np.all(O[ok]>=available[ix[ok]])
hist=(available<C)&valid
b1,a1=np.polyfit(x[hist],xn[hist],1);b2,a2=np.polyfit(x[hist],xr[hist],1)
r=(xn-(a1+b1*x))-(xr-(a2+b2*x))
def logit(q):q=np.clip(q,1e-10,1-1e-10);return np.log(q/(1-q))
def ba(p,q):return sum(float(np.mean(p[q==c]==c)) for c in (0,1))/2
YY=y[ev]; T=cut[ev]; O0=O[ev]; M=O0.astype('datetime64[s]').astype('datetime64[M]')
groups=[np.flatnonzero(M==j) for j in np.unique(M)]
out=dict(train=int(sum(tr)),matched=int(sum(te)),monitor=int(sum(ev)),beta_vxn=float(b1),beta_rvx=float(b2),
 ref_full=ba(T,YY),ref_fresh=ba(cut[te],y[te]),ref_brier=float(np.square(p[ev]-YY).mean()),clocks={})
for lag in [0,1]:
 j=np.maximum(ix-lag,0); assert np.all(available[j[ok]]<=O[ok])
 age=(O-available[np.maximum(ix,0)])/86400-.5
 f=np.column_stack([age,x[j]/float(x[j][tr].std()),r[j]/float(r[j][tr].std())])
 arms={};preds={}
 for a,k in [('age',1),('vix',2),('breadth',3)]:
  X=f[tr,:k];u=logit(p[tr]);Y=y[tr]
  def loss(beta):
   l=u+X@beta
   return float(np.mean(np.logaddexp(0,l)-Y*l)+.01*np.square(beta).sum()),(X.T@(expit(l)-Y))/len(Y)+.02*beta
  fit=minimize(loss,np.zeros(k),method='BFGS',jac=True,tol=1e-8)
  assert fit.success or np.linalg.norm(fit.jac)<1e-6
  prob=p.copy();prob[te]=expit(logit(p[te])+f[te,:k]@fit.x)
  assert np.array_equal(prob[~te],p[~te]);q=prob[ev]>prior[ev];preds[a]=q
  arms[a]=dict(ba=ba(q,YY),fresh=ba(prob[te]>prior[te],y[te]),brier=float(np.square(prob[ev]-YY).mean()),repair=int(sum((T!=YY)&(q==YY))),harm=int(sum((T==YY)&(q!=YY))),beta=fit.x.tolist())
 rng=np.random.default_rng(141050); dd=[]
 for draw in rng.integers(len(groups),size=(4096,len(groups))):
  i=np.concatenate([groups[g] for g in draw]); z=YY[i]
  w=ba(preds['breadth'][i],z)
  dd.append([w-ba(x[i],z) for x in (T,preds['vix'],preds['age'])])
 out['clocks'][lag]=dict(arms=arms,q05=np.quantile(dd,.05,axis=0).tolist(),q95=np.quantile(dd,.95,axis=0).tolist())
print(json.dumps(out))
