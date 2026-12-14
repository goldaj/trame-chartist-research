import csv,hashlib, json, math, sys
from pathlib import Path
from xml.etree import ElementTree as X
from decimal import Decimal as D
from collections import Counter
Q,R=map(Path,sys.argv[1:3])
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
   out[d]=[D(i.text) for i in v];N[y][0]+=1
 return out,N

real,rn=rate(Q,'real','TC'); nominal,nn=rate(R,'yield','BC')
t=sorted(real.keys()&nominal.keys());u,v=[{j:i for i,j in enumerate(sorted(k))} for k in (real,nominal)]
dates=[(i,j) for i,j in zip(t[:-1],t[1:]) if all(m[j]==m[i]+1 for m in (u,v))]
def c(s):return s[1]-(D('.8')*s[0]+D('.2')*s[2])
def sg(x):return int(x>0)-int(x<0)

import numpy as np
from datetime import datetime,timezone
from scipy.special import expit,logit
from scipy.optimize import minimize
v=[];pub=[]
for a,b in dates:
    r=[100*(y-x) for x,y in zip(real[a],real[b])]
    n=[100*(y-x) for x,y in zip(nominal[a],nominal[b])]
    m=[y-x for x,y in zip(r,n)]
    assert c(r)+c(m)==c(n)
    v.append([r[1],r[2]-r[0],c(r),c(m)])
    pub.append(int(datetime.fromisoformat(b+'T06:00:00+00:00').timestamp())+86400)
V=np.asarray(v,dtype=float);P=np.asarray(pub);assert (np.diff(P)>0).all()
f=Path(sys.argv[3]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (t%3600==0).all() and (np.diff(t)>0).all()
C=1546300800;O=t-3600;y=z['y'].astype(bool);p=z['cut'];prior=z['prior'];base=p>prior
J=np.searchsorted(P,O,side='right')-1;K=np.maximum(J,1);age=(O-P[K])/86400
E=(J>=1)&(age>=0)&(age<1);A=(t<C)&E;B=(O>=C);S=B&E
assert (P[K[S]]<=O[S]).all() and (P[K[S]-1]<P[K[S]]).all()
def ba(g):return float(np.mean([(g[B&(y==c)]==c).mean() for c in (0,1)]))
M=O.astype('datetime64[s]').astype('datetime64[M]')
out=dict(train=int(sum(A)),matched=int(sum(S)),monitor=int(sum(B)),base=ba(base),brier=float(np.square(p[B]-y[B]).mean()),pins=pins,arms={})
F=V[K];lp=logit(np.clip(p,1e-10,1-1e-10))
_,ix,count=np.unique(K[A],return_inverse=True,return_counts=True)
weights=1./count[ix];weights/=weights.sum()
out['train_publications']=len(count);out['monitor_publications']=int(np.unique(K[S]).size)
g=(age-.5)
for name,x in [('age_only',g[:,None]),('real10',np.c_[g,F[:,:1]]),('slope',np.c_[g,F[:,:2]]),('real_butterfly',np.c_[g,F[:,:3]]),('decomposed',np.c_[g,F]),('previous_butterfly',np.c_[g,F[:,:2],V[K-1,2]])]:
 sd=x[A].std(0);x=x/np.where(sd>0,sd,1)
 X=x[A];P0=lp[A];Y=y[A]
 def loss(beta):
  l=P0+X@beta
  return float(weights@(np.logaddexp(0,l)-Y*l)+.01*beta@beta),X.T@((expit(l)-Y)*weights)+.02*beta
 fit=minimize(loss,np.zeros(X.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-6
 pp=p.copy();pp[S]=expit(lp[S]+x[S]@fit.x);q=pp>prior
 d=q!=base;rp=B&d&(q==y);ha=B&d&(base==y)
 rows=np.array([[sum(m&rp&(y==v))-sum(m&ha&(y==v)) for v in (0,1)]+[sum(m&(y==v)) for v in (0,1)] for k in np.unique(M[B]) for m in [B&(M==k)]])
 boot=rows[np.random.default_rng(42).integers(0,len(rows),(4096,len(rows)))].sum(1)
 out['arms'][name]=dict(ba=ba(q),brier=float(np.square(pp[B]-y[B]).mean()),repairs=int(rp.sum()),harms=int(ha.sum()),p05_pp=float(np.quantile(50*(boot[:,:2]/boot[:,2:]).sum(1),.05)))
print(json.dumps(out))
