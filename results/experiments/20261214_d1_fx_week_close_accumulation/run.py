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
from scipy.special import expit
from scipy.optimize import minimize
a=D[:,0]-D[:,2];b=D[:,1]-D[:,2];cross=b-a
dates=[datetime.fromisoformat(d).date() for d in dates[1:]]
tz=ZoneInfo('America/Toronto')
def midnight(d):return int(datetime.combine(d,time(0),tz).timestamp())
daily=np.array([midnight(d+timedelta(days=1)) for d in dates])
W={}
for i,d in enumerate(dates):
 g=d+timedelta(days=7-d.weekday())
 W[midnight(g+timedelta(days=1))]=i
weekly=np.array(sorted(W));ids=np.array([W[w] for w in weekly])
ad=np.searchsorted(daily,O,side='right')-1;aw=np.searchsorted(weekly,O,side='right')-1
S=(ad>=0)&(aw>=0)
d0=O-daily[np.maximum(ad,0)];w0=O-weekly[np.maximum(aw,0)]
mask=S&(d0>=0)&(w0>=0)&(d0<86400)&(w0<86400)
tr=(t<C)&mask;ev=O>=C;te=ev&mask
mask&=aw>=1;tr=(t<C)&mask;te=ev&mask
def logit(q):q=np.clip(q,1e-10,1-1e-10);return np.log(q/(1-q))
def ba(p,q):return sum(float(np.mean(p[q==c]==c)) for c in (0,1))/2
YY=y[ev]; T=cut[ev]; O0=O[ev]; M=O0.astype('datetime64[s]').astype('datetime64[M]')
groups=[np.flatnonzero(M==j) for j in np.unique(M)]
out=dict(train=int(sum(tr)),matched=int(sum(te)),monitor=int(sum(ev)),ref=ba(T,YY),ref_fresh=ba(cut[te],y[te]),ref_brier=float(np.square(p[ev]-YY).mean()),
 drops_date=int(sum(mask&ev&(ad!=ids[np.maximum(aw,0)]))),sign_opposed=int(sum(mask&ev&(cross[np.maximum(ad,0)]*cross[ids[np.maximum(aw,0)]]<0))),arms={})
preds={}
I=np.maximum(aw,0)
L=np.log(np.asarray([x[1:] for x in rows]))
CW=np.zeros_like(L[ids])
CW[1:]=L[ids[1:]+1]-L[ids[:-1]+1]
assert (I[mask]>0).all() and (weekly[I[mask]]<=O[mask]).all()

for name,F in [('weekly_last_day',np.column_stack([w0/86400-.5,D[ids[I],2],cross[ids[I]]])),('weekly_cumulative',np.column_stack([w0/86400-.5,CW[I,2],CW[I,1]-CW[I,0]])),('age_only',(w0/86400-.5)[:,None])]:
 F=F/F[tr].std(axis=0)
 X=F[tr];u=logit(p[tr]);Y=y[tr]
 def loss(beta):
  l=u+X@beta
  return float(np.mean(np.logaddexp(0,l)-Y*l)+.01*np.square(beta).sum()),(X.T@(expit(l)-Y))/len(Y)+.02*beta
 fit=minimize(loss,np.zeros(X.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-6
 P1=p.copy();P1[te]=expit(logit(p[te])+F[te]@fit.x)
 assert np.array_equal(P1[~te],p[~te]);q=P1[ev]>prior[ev];preds[name]=q
 out['arms'][name]=dict(ba=ba(q,YY),brier=float(np.square(P1[ev]-YY).mean()),repair=int(sum((T!=YY)&(q==YY))),harm=int(sum((T==YY)&(q!=YY))))
out['prediction_diff']=int(sum(preds['weekly_last_day']!=preds['weekly_cumulative']))
rng=np.random.default_rng(141142);dd=[]
for draw in rng.integers(len(groups),size=(4096,len(groups))):
 i=np.concatenate([groups[g] for g in draw]); z=YY[i]
 base=ba(T[i],z);a=ba(preds['weekly_last_day'][i],z);b=ba(preds['weekly_cumulative'][i],z);c=ba(preds['age_only'][i],z)
 dd.append([a-base,b-base,a-b,c-base])
out['q05']=np.quantile(dd,.05,axis=0).tolist();out['q95']=np.quantile(dd,.95,axis=0).tolist()
print(json.dumps(out))
