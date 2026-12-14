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
from xml.etree import ElementTree as XML
pins=json.loads(Path(sys.argv[3]).read_text())['pins']
D={}
exceptions={'2018-09-17','2018-09-18','2019-01-14','2019-02-20'}
for book,tag,root in [('yield','BC',R/'treasury_sources'),('real','TC',Path(sys.argv[2]))]:
 V={}
 for year in range(2017,2022):
  fn=f'{book}-{year}.xml';f=root/fn
  assert hash(f)==pins[fn]
  for a in XML.parse(f).findall('.//{*}properties'):
   d=a.find('{*}NEW_DATE').text[:10];assert d[:4]==str(year) and d<'2022-01-01'
   if d>='2021-12-06':continue
   fields=[a.find('{*}'+tag+'_'+str(j)+'YEAR') for j in (5,10,30)]
   if any(x is None or x.text is None for x in fields):continue
   assert d not in V;V[d]=[float(k.text) for k in fields]
 D[book]=V
days=sorted(set(D['real'])&set(D['yield']))
calendar=[{d:i for i,d in enumerate(sorted(k))} for k in D.values()]
valid=np.array([p not in exceptions and q not in exceptions and all(c[q]==c[p]+1 for c in calendar) for p,q in zip(days[:-1],days[1:])])
def fields(book):
 x=np.diff([D[book][p] for p in days],axis=0)
 return np.column_stack([x[:,1],x[:,2]-x[:,0],x[:,1]-.8*x[:,0]-.2*x[:,2]])
A,B=map(fields,('real','yield'));d=days[1:]
tz=ZoneInfo('America/New_York')
available=np.array([int(datetime.combine(datetime.fromisoformat(j).date()+timedelta(days=1),time(0),tz).timestamp()) for j in d])
ix=np.searchsorted(available,O,side='right')-1
assert np.all(available[ix[ix>=0]]<=O[ix>=0])
ok=(ix>=1)&valid[np.maximum(ix,0)]&valid[np.maximum(ix-1,0)]
from scipy.special import expit
from scipy.optimize import minimize
fresh=(O-available[np.maximum(ix,0)]<86400)&ok
tr=(t<C)&fresh; ev=O>=C; te=ev&fresh
assert sum(tr)>680 and sum(te)>450 and np.all(O[ok]>=available[ix[ok]])
def logit(q):q=np.clip(q,1e-10,1-1e-10);return np.log(q/(1-q))
def ba(p,q):return sum(float(np.mean(p[q==c]==c)) for c in (0,1))/2
YY=y[ev]; T=cut[ev]; O0=O[ev]; M=O0.astype('datetime64[s]').astype('datetime64[M]')
groups=[np.flatnonzero(M==j) for j in np.unique(M)]
out=dict(train=int(sum(tr)),matched=int(sum(te)),monitor=int(sum(ev)),
 ref_full=ba(T,YY),ref_fresh=ba(cut[te],y[te]),ref_brier=float(np.square(p[ev]-YY).mean()),clocks={})
for lag in [0,1]:
 j=np.maximum(ix-lag,0); assert np.all(available[j[ok]]<=O[ok])
 age=(O-available[np.maximum(ix,0)])/86400-.5
 r=np.column_stack([A[j],B[j]]); f=np.column_stack([age,r/r[tr].std(axis=0)])
 arms={};preds={}
 for a,k in [('age',[0]),('level_real',[0,1]),('level_nominal',[0,4]),('curve_real',[0,1,2,3]),('curve_nominal',[0,4,5,6])]:
  X=f[tr][:,k];u=logit(p[tr]);Y=y[tr]
  def loss(beta):
   l=u+X@beta
   return float(np.mean(np.logaddexp(0,l)-Y*l)+.01*np.square(beta).sum()),(X.T@(expit(l)-Y))/len(Y)+.02*beta
  fit=minimize(loss,np.zeros(len(k)),method='BFGS',jac=True,tol=1e-8)
  assert fit.success or np.linalg.norm(fit.jac)<1e-6
  prob=p.copy();prob[te]=expit(logit(p[te])+f[te][:,k]@fit.x)
  assert np.array_equal(prob[~te],p[~te]);q=prob[ev]>prior[ev];preds[a]=q
  arms[a]=dict(ba=ba(q,YY),fresh=ba(prob[te]>prior[te],y[te]),brier=float(np.square(prob[ev]-YY).mean()),repair=int(sum((T!=YY)&(q==YY))),harm=int(sum((T==YY)&(q!=YY))),beta=fit.x.tolist())
 rng=np.random.default_rng(141102); dd=[]
 for draw in rng.integers(len(groups),size=(4096,len(groups))):
  i=np.concatenate([groups[g] for g in draw]); z=YY[i]
  w=ba(preds['curve_real'][i],z)
  dd.append([w-ba(x[i],z) for x in (T,preds['level_real'],preds['curve_nominal'])])
 out['clocks'][lag]=dict(arms=arms,q05=np.quantile(dd,.05,axis=0).tolist(),q95=np.quantile(dd,.95,axis=0).tolist())
print(json.dumps(out))
