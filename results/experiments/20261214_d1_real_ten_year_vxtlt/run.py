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
Q={}
for name,hashv in [
 ('VIX','1e3016ca9fa8cc0e5b51e981d0fabd8ab3bf9e4baab0e810187059c0be0a064d'),
 ('VXTLT','84132af67d32bf12e62c370d3e88429fef90d6de82c3e2f17596dcda704fca02')]:
 f=Path(sys.argv[2] if name=='VIX' else sys.argv[3])/(name+'_2017_2021.csv'); assert hash(f)==hashv
 with f.open() as s:Q[name]={d:float(v) for d,v in csv.reader(s)}
 assert max(Q[name])<'2022-01-01'
from xml.etree import ElementTree as XML
P={2017:'ab84933e840ff4772b1e34a8998f60dc69533533bc16cba4df3e3dbd6de1fbec',2018:'7a5d05e7425195784ffb6108f87bdcfe79fc6c54c38a0bd39890b5e17d03e062',2019:'526ee267e36f080d5519445b711a09683dcd01df2f71775424280d126cff0561',2020:'59444366e710574c87cce249192d24dcb688915df77533757d0786e6f3cc9736',2021:'879fb2f5bb2f0cee08971ba17fd2e98f304342c64622ce2ecad267a40ad430ef'}
N={}
for a,k in P.items():
 f=R/'treasury_sources'/f'yield-{a}.xml';assert hash(f)==k
 for node in XML.parse(f).findall('.//{*}properties'):
  d0=node.find('{*}NEW_DATE').text[:10];assert d0<'2022-01-01' and d0[:4]==str(a)
  if d0>='2021-12-06':continue
  elem=node.find('{*}BC_10YEAR')
  if elem is not None and elem.text:N[d0]=float(elem.text)
cal={v:i for i,v in enumerate(sorted(N))}
W={}
YP={2017:'a4379b97527ec15e8ca7fb62c8939b066ab7956cd9afa07a6458a2fa9c433e2d',2018:'c96dd5b47d4c8accdcf907fee9c95a2073e04966aa299f5e60bfe278347a7fe3',2019:'c045aee15a751f513a44258d8894605a4b5358b865e0f46a2e34c35e51acc719',2020:'116ac7bd9d93fceaa6dd2a671d069a4c8d67e7f08e75966cebea12c4da253268',2021:'ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004'}
for a,k in YP.items():
 f=Path(sys.argv[4])/f'real-{a}.xml';assert hash(f)==k
 for node in XML.parse(f).findall('.//{*}properties'):
  d0=node.find('{*}NEW_DATE').text[:10]; assert d0<'2022-01-01' and d0[:4]==str(a)
  if d0>='2021-12-06':continue
  elem=node.find('{*}TC_10YEAR')
  if elem is not None and elem.text:W[d0]=float(elem.text)
cal={v:i for i,v in enumerate(sorted(N))};calR={v:i for i,v in enumerate(sorted(W))};calB={v:i for i,v in enumerate(sorted(Q['VXTLT']))}
d=sorted(Q['VIX'])
valid=np.array([all(j in Q['VXTLT'] and j in N and j in W for j in pair) and all(qq[pair[1]]-qq[pair[0]]==1 for qq in (cal,calR,calB)) for pair in zip(d[:-1],d[1:])])
nom=np.diff([N.get(j,np.nan) for j in d]); real=np.diff([W.get(j,np.nan) for j in d])
x,zv=[np.diff(np.log([Q[k].get(j,np.nan) for j in d])) for k in ('VIX','VXTLT')];d=d[1:]
tz=ZoneInfo('America/New_York')
available=np.array([int(datetime.combine(datetime.fromisoformat(j).date()+timedelta(days=1),time(0),tz).timestamp()) for j in d])
ix=np.searchsorted(available,O,side='right')-1
assert np.all(available[ix[ix>=0]]<=O[ix>=0])
ok=(ix>=1)&valid[np.maximum(ix,0)]&valid[np.maximum(ix-1,0)]
from scipy.special import expit
from scipy.optimize import minimize
fresh=(O-available[np.maximum(ix,0)]<86400)&ok
def logit(q):q=np.clip(q,1e-10,1-1e-10);return np.log(q/(1-q))
margin=np.abs(logit(p)-logit(prior)); level=float(np.quantile(margin[fresh&(t<C)],.25))
tr=(t<C)&fresh&(margin<level); ev=O>=C; te=ev&fresh&(margin<level)
assert sum(tr)==182 and sum(te)==91 and np.all(O[ok]>=available[ix[ok]])
hist=(available<C)&valid
b,a=np.polyfit(x[hist],zv[hist],1)
r=zv-(a+b*x)
def ba(p,q):return sum(float(np.mean(p[q==c]==c)) for c in (0,1))/2
YY=y[ev]; T=cut[ev]; O0=O[ev]; M=O0.astype('datetime64[s]').astype('datetime64[M]')
groups=[np.flatnonzero(M==j) for j in np.unique(M)]
out=dict(train=int(sum(tr)),matched=int(sum(te)),monitor=int(sum(ev)),margin=level,beta=float(b),
 ref_full=ba(T,YY),ref_fresh=ba(cut[te],y[te]),ref_brier=float(np.square(p[ev]-YY).mean()),clocks={})
for lag in [0,1]:
 j=np.maximum(ix-lag,0); assert np.all(available[j[ok]]<=O[ok])
 age=(O-available[np.maximum(ix,0)])/86400-.5
 allcols=[x[j],r[j],nom[j],r[j]*np.sign(nom[j]),real[j],r[j]*np.sign(real[j])]
 f=np.column_stack([age,*[q/float(q[tr].std()) for q in allcols]])
 arms={};preds={}
 for a,k in [('vix',[0,1]),('treasury',[0,1,2]),('nominal',[0,1,2,3,4]),('real',[0,1,2,5,6])]:
  f0=f[:,k];X=f0[tr];u=logit(p[tr]);Y=y[tr]
  def loss(beta):
   l=u+X@beta
   return float(np.mean(np.logaddexp(0,l)-Y*l)+.01*np.square(beta).sum()),(X.T@(expit(l)-Y))/len(Y)+.02*beta
  fit=minimize(loss,np.zeros(len(k)),method='BFGS',jac=True,tol=1e-8)
  assert fit.success or np.linalg.norm(fit.jac)<1e-6
  prob=p.copy();prob[te]=expit(logit(p[te])+f0[te]@fit.x)
  assert np.array_equal(prob[~te],p[~te]);q=prob[ev]>prior[ev];preds[a]=q
  arms[a]=dict(ba=ba(q,YY),fresh=ba(prob[te]>prior[te],y[te]),brier=float(np.square(prob[ev]-YY).mean()),repair=int(sum((T!=YY)&(q==YY))),harm=int(sum((T==YY)&(q!=YY))),beta=fit.x.tolist())
 rng=np.random.default_rng(141057); dd=[]
 for draw in rng.integers(len(groups),size=(4096,len(groups))):
  i=np.concatenate([groups[g] for g in draw]); z=YY[i]
  w=ba(preds['real'][i],z)
  dd.append([w-ba(x[i],z) for x in (T,preds['treasury'],preds['nominal'])])
 out['clocks'][lag]=dict(arms=arms,q05=np.quantile(dd,.05,axis=0).tolist(),q95=np.quantile(dd,.95,axis=0).tolist())
print(json.dumps(out))
