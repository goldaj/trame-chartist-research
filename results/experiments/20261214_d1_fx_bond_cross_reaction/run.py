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
FX={d:(c,j,u) for d,c,j,u in rows};PUB={}
for key,fp in [
 ('vix','1e3016ca9fa8cc0e5b51e981d0fabd8ab3bf9e4baab0e810187059c0be0a064d'),
 ('bond','84132af67d32bf12e62c370d3e88429fef90d6de82c3e2f17596dcda704fca02')]:
 f=Path(sys.argv[3 if key=='vix' else 4]);assert hash(f)==fp
 with f.open() as s:PUB[key]={d:float(v) for d,v in csv.reader(s)}
 assert max(PUB[key])<'2022-01-01'
dates=sorted(set(FX)&set(PUB['vix'])&set(PUB['bond']));cal=[{d:i for i,d in enumerate(sorted(k))} for k in (FX,PUB['vix'],PUB['bond'])]
V,B=[np.diff(np.log([D[d] for d in dates])) for D in (PUB['vix'],PUB['bond'])]
F=np.diff(np.log([FX[d] for d in dates]),axis=0);cross=F[:,1]-F[:,0];us=F[:,2]
valid=np.array([all(c[b]-c[a]==1 for c in cal) for a,b in zip(dates[:-1],dates[1:])]);dates=dates[1:];assert sum(valid)==1088
tz=ZoneInfo('America/Toronto')
available=np.array([int(datetime.combine(datetime.fromisoformat(j).date()+timedelta(days=1),time(0),tz).timestamp()) for j in dates])
ix=np.searchsorted(available,O,side='right')-1
assert np.all(available[ix[ix>=0]]<=O[ix>=0])
ok=(ix>=1)&valid[np.maximum(ix,0)]&valid[np.maximum(ix-1,0)]
from scipy.special import expit
from scipy.optimize import minimize
fresh=(O-available[np.maximum(ix,0)]<86400)&ok
tr=(t<C)&fresh; ev=O>=C; te=ev&fresh
assert sum(tr)>530 and sum(te)>410
g=(available<C)&valid;b,k=np.polyfit(V[g],B[g],1);r=B-(k+b*V)
def logit(q):q=np.clip(q,1e-10,1-1e-10);return np.log(q/(1-q))
def ba(p,q):return sum(float(np.mean(p[q==c]==c)) for c in (0,1))/2
YY=y[ev]; T=cut[ev]; O0=O[ev]; M=O0.astype('datetime64[s]').astype('datetime64[M]')
groups=[np.flatnonzero(M==j) for j in np.unique(M)]
out=dict(train=int(sum(tr)),matched=int(sum(te)),monitor=int(sum(ev)),vx_beta=float(b),
 ref_full=ba(T,YY),ref_fresh=ba(cut[te],y[te]),ref_brier=float(np.square(p[ev]-YY).mean()),clocks={})
for lag in [0,1]:
 j=np.maximum(ix-lag,0); assert np.all(available[j[ok]]<=O[ok])
 age=(O-available[np.maximum(ix,0)])/86400-.5
 Z=np.column_stack([V[j],us[j],cross[j],r[j]]); Z=Z/Z[tr].std(axis=0); f=np.column_stack([age,Z,Z[:,2]*Z[:,3]])
 arms={};preds={}
 for a,k in [('base',3),('additive',5),('joint',6)]:
  X=f[tr,:k];u=logit(p[tr]);Y=y[tr]
  def loss(beta):
   l=u+X@beta
   return float(np.mean(np.logaddexp(0,l)-Y*l)+.01*np.square(beta).sum()),(X.T@(expit(l)-Y))/len(Y)+.02*beta
  fit=minimize(loss,np.zeros(k),method='BFGS',jac=True,tol=1e-8)
  assert fit.success or np.linalg.norm(fit.jac)<1e-6
  prob=p.copy();prob[te]=expit(logit(p[te])+f[te,:k]@fit.x)
  assert np.array_equal(prob[~te],p[~te]);q=prob[ev]>prior[ev];preds[a]=q
  arms[a]=dict(ba=ba(q,YY),fresh=ba(prob[te]>prior[te],y[te]),brier=float(np.square(prob[ev]-YY).mean()),repair=int(sum((T!=YY)&(q==YY))),harm=int(sum((T==YY)&(q!=YY))),beta=fit.x.tolist())
 rng=np.random.default_rng(141132); dd=[]
 for draw in rng.integers(len(groups),size=(4096,len(groups))):
  i=np.concatenate([groups[g] for g in draw]); z=YY[i]
  w=ba(preds['joint'][i],z)
  dd.append([w-ba(x[i],z) for x in (T,preds['additive'],preds['base'])])
 out["clocks"][lag]=dict(arms=arms,opposed=int(sum(cross[j][te]*r[j][te]<0)),q05=np.quantile(dd,.05,axis=0).tolist(),q95=np.quantile(dd,.95,axis=0).tolist())
print(json.dumps(out))
