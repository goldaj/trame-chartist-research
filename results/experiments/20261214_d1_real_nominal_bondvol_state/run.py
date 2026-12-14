import numpy as np,sys,json,hashlib,csv
from pathlib import Path
from datetime import datetime,time,timedelta
from zoneinfo import ZoneInfo
from pandas.tseries.holiday import USFederalHolidayCalendar
from scipy.special import expit,logit
from scipy.optimize import minimize
f=Path(sys.argv[1]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (t%86400==0).all()
O=t-86400;y=z['y'].astype(bool);p=z['additive'];cut=p>z['prior'];B=O>=1577836800
import csv,hashlib, json, math, sys
from pathlib import Path
from xml.etree import ElementTree as X
import numpy as np
Q,R,V=map(Path,sys.argv[2:5])
A='2021-12-06'; pins={}
def rate(dir,n,tag):
 out={}; N={}
 for y in range(2017,2022):
  f=dir/f'{n}-{y}.xml';pins[f.name]=hashlib.sha256(f.read_bytes()).hexdigest()
  doc=X.parse(f); title=doc.getroot().find('{*}title').text
  assert title==('DailyTreasuryRealYieldCurveRateData' if n=='real' else 'DailyTreasuryYieldCurveRateData')
  N[y]=[0,0]
  for p in doc.findall('.//{*}properties'):
   d=p.find('{*}NEW_DATE').text[:10]; assert d[:4]==str(y) and '2017-01-01'<=d<'2022-01-01'
   if d>=A:continue
   v=[p.find('{*}'+tag+'_'+str(t)+'YEAR') for t in (5,10,30)]
   if any(i is None or i.text is None for i in v):N[y][1]+=1;continue
   assert d not in out
   out[d]=[float(i.text) for i in v];N[y][0]+=1
 return out,N
real,rn=rate(Q,'real','TC'); nominal,nn=rate(R,'yield','BC')
with V.open() as f:B={k:float(v) for k,v in csv.reader(f)}
assert min(B)>= '2017-01-01' and max(B)<'2022-01-01'
pins['VXTLT']=hashlib.sha256(V.read_bytes()).hexdigest()
t=sorted(real.keys()&nominal.keys()&B.keys());u,v,w=[{j:i for i,j in enumerate(sorted(k))} for k in (real,nominal,B)]
consecutive=[(i,j) for i,j in zip(t[:-1],t[1:]) if all(m[j]==m[i]+1 for m in (u,v,w))]
assert pins=={'real-2017.xml': 'a4379b97527ec15e8ca7fb62c8939b066ab7956cd9afa07a6458a2fa9c433e2d', 'real-2018.xml': 'c96dd5b47d4c8accdcf907fee9c95a2073e04966aa299f5e60bfe278347a7fe3', 'real-2019.xml': 'c045aee15a751f513a44258d8894605a4b5358b865e0f46a2e34c35e51acc719', 'real-2020.xml': '116ac7bd9d93fceaa6dd2a671d069a4c8d67e7f08e75966cebea12c4da253268', 'real-2021.xml': 'ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004', 'yield-2017.xml': 'ab84933e840ff4772b1e34a8998f60dc69533533bc16cba4df3e3dbd6de1fbec', 'yield-2018.xml': '7a5d05e7425195784ffb6108f87bdcfe79fc6c54c38a0bd39890b5e17d03e062', 'yield-2019.xml': '526ee267e36f080d5519445b711a09683dcd01df2f71775424280d126cff0561', 'yield-2020.xml': '59444366e710574c87cce249192d24dcb688915df77533757d0786e6f3cc9736', 'yield-2021.xml': '879fb2f5bb2f0cee08971ba17fd2e98f304342c64622ce2ecad267a40ad430ef', 'VXTLT': '84132af67d32bf12e62c370d3e88429fef90d6de82c3e2f17596dcda704fca02'}
# keep the latest calendar date even when the matched transition is absent
key={j:i for i,j in consecutive}
all_dates=sorted(real.keys()|nominal.keys()|B.keys())
P=np.array([int(datetime.fromisoformat(j).replace(tzinfo=ZoneInfo('UTC')).timestamp())+129600 for j in all_dates])
idx=np.searchsorted(P,O,side='right')-1;k=np.maximum(idx,0);age=(O-P[k])/86400
X0=np.full((len(all_dates),4),np.nan)
for j,d in enumerate(all_dates):
 if d not in key:continue
 prev=key[d];r=np.asarray(real[d])-real[prev];n=np.asarray(nominal[d])-nominal[prev]
 X0[j]=[r[1],n[1],r[1]-r[0],math.log(B[d]/B[prev])]
real,nom,rot,vol=X0[k].T
common=(idx>=0)&(age>=0)&(age<1)&np.isfinite(X0[k]).all(1)
t=z["t"]
B=O>=1577836800
lp=logit(np.clip(p,1e-10,1-1e-10));M=O.astype('datetime64[s]').astype('datetime64[M]')
def ba(q):return float(np.mean([(q[B&(y==c)]==c).mean() for c in (0,1)]))
out=dict(monitor_n=int(sum(B)),base=ba(cut),arms={});pred={}
def run(name,X,eligible):
 A=(t<1577836800)&eligible;J=B&eligible
 assert A.sum()>100 and J.sum()>100
 Q=X[A]; scale=np.std(Q,axis=0);scale[scale==0]=1
 X=X/scale;Q=X[A];base=lp[A];Y=y[A]
 def loss(w):
  l=base+Q@w
  return float(np.mean(np.logaddexp(0,l)-Y*l)+.01*(w@w)),Q.T@(expit(l)-Y)/len(Y)+.02*w
 fit=minimize(loss,np.zeros(X.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-6
 pp=p.copy();pp[J]=expit(lp[J]+X[J]@fit.x)
 q=pp>z['prior'];d=B&(q!=cut);w=(cut!=y)
 b=np.array([[sum(m&d&w&(y==c))-sum(m&d&~w&(y==c)) for c in (0,1)]+[sum(m&(y==c)) for c in (0,1)] for k in np.unique(M[B]) for m in [B&(M==k)]])
 boot=b[np.random.default_rng(42).integers(0,len(b),(4096,len(b)))].sum(1)
 out['arms'][name]=dict(train=int(sum(A)),matched=int(sum(J)),ba=ba(q),repairs=int(sum(d&w)),harms=int(sum(d&~w)),p05_p95_pp=np.quantile(50*(boot[:,:2]/boot[:,2:]).sum(1),[.05,.95]).tolist())
comp=nom-real
den=np.abs(real)+np.abs(comp)
common &= den>0
ratio=np.divide(np.abs(real),den,out=np.zeros_like(real),where=den>0)-.5
out['same_mask_dates']=int(np.unique(k[B&common]).size)
out['ratio_real_majority']=int(sum(B&common&(ratio>0)))
for name,v in {"age":age-.5,"real":real,"compensation":comp,"sign_real":np.sign(real),"ratio":ratio,"vol_sign":np.sign(vol),"ratio_times_vol_sign": ratio*np.sign(vol)}.items():run(name,v[:,None],common)
run('local_components',np.c_[real,comp,rot],common)
print(json.dumps(out))
