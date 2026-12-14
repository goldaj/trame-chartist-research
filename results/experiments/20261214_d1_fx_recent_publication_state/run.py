import csv, sys, json, hashlib
from pathlib import Path
from datetime import datetime,time,timedelta
from zoneinfo import ZoneInfo
import numpy as np
from sklearn.linear_model import LogisticRegression 
from sklearn.preprocessing import StandardScaler
R=Path(sys.argv[1]); C=1577836800; E=1640995200; H=86400
def hash(f):return hashlib.sha256(f.read_bytes()).hexdigest()
F=R/'daily39/private_predictions.npz';assert hash(F)=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
z=np.load(F);t=z['t'];assert (t<E).all() and (np.diff(t)>0).all() and (t%H==0).all()
O=t-H; y=z['y'].astype(bool); p=z['additive']; prior=z['prior']; cut=p>prior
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
age=(O-available[np.maximum(ix,0)])/86400
fresh=(age<1)&ok;wide=(age<3)&ok
assert sum(fresh&(t<C))>625 and sum(wide&(t<C))>940
ev=O>=C
def logit(q):q=np.clip(q,1e-10,1-1e-10);return np.log(q/(1-q))
def ba(p,q):return sum(float(np.mean(p[q==c]==c)) for c in (0,1))/2
YY=y[ev]; T=cut[ev]; O0=O[ev]; M=O0.astype('datetime64[s]').astype('datetime64[M]')
groups=[np.flatnonzero(M==j) for j in np.unique(M)]
out=dict(monitor=int(sum(ev)),ref=ba(T,YY),ref_brier=float(np.square(p[ev]-YY).mean()),coverage_24=int(sum(ev&fresh)),coverage_72=int(sum(ev&wide)),arms={})
j=np.maximum(ix,0); assert np.all(available[j[ok]]<=O[ok])
G=np.column_stack([age-.5,common[j],cross[j]]);preds={}
for name,cols,mask in [('age',[0],fresh),('hard',[0,1,2],fresh),('decay',[0,1,2],wide)]:
 tr=(t<C)&mask;te=ev&mask
 W=G[:,cols];W=W/W[tr].std(axis=0)
 if name=='decay': W=W*np.exp(-np.maximum(age,0))[:,None]
 X=W[tr];u=logit(p[tr]);Y=y[tr]
 def loss(beta):
  l=u+X@beta
  return float(np.mean(np.logaddexp(0,l)-Y*l)+.01*np.square(beta).sum()),(X.T@(expit(l)-Y))/len(Y)+.02*beta
 fit=minimize(loss,np.zeros(len(cols)),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-6
 prob=p.copy();prob[te]=expit(logit(p[te])+W[te]@fit.x)
 assert np.array_equal(prob[~te],p[~te]);q=prob[ev]>prior[ev];preds[name]=q
 def stats(m):
  return dict(n=int(sum(m)),ba=ba(q[m],YY[m]),ref=ba(T[m],YY[m]),repair=int(sum(m&(T!=YY)&(q==YY))),harm=int(sum(m&(T==YY)&(q!=YY))))
 out['arms'][name]=dict(ba=ba(q,YY),brier=float(np.square(prob[ev]-YY).mean()),both=stats(np.ones(len(YY),bool)),fresh=stats(fresh[ev]),stale=stats((wide&~fresh)[ev]),fit_n=int(sum(tr)))
rng=np.random.default_rng(141137); dd=[]
for draw in rng.integers(len(groups),size=(4096,len(groups))):
 i=np.concatenate([groups[g] for g in draw]); z=YY[i]
 w=ba(preds['decay'][i],z)
 dd.append([w-ba(x[i],z) for x in (T,preds['hard'],preds['age'])])
out['q05']=np.quantile(dd,.05,axis=0).tolist();out['q95']=np.quantile(dd,.95,axis=0).tolist()
print(json.dumps(out))
