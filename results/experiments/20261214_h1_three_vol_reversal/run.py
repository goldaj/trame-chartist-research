import sys,json,hashlib
from pathlib import Path
from datetime import date
def read(n,h):
 f=Path(sys.argv[n]);assert hashlib.sha256(f.read_bytes()).hexdigest()==h
 pairs=[(date.fromisoformat(x),float(y)) for line in f.read_text().splitlines() for x,y in [line.split(',')]]
 assert all('2017-01-01'<=str(k)<'2022-01-01' and v>0 for k,v in pairs) and all(a[0]<b[0] for a,b in zip(pairs,pairs[1:]))
 return dict(pairs)
from datetime import datetime,time,timedelta
from zoneinfo import ZoneInfo
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import minimize
a=read(1,'84132af67d32bf12e62c370d3e88429fef90d6de82c3e2f17596dcda704fca02')
b=read(2,'1e3016ca9fa8cc0e5b51e981d0fabd8ab3bf9e4baab0e810187059c0be0a064d')
g=read(4,"9a3ce9fc4c8964c5a0161e8094e6936489e2c669b6a03593f90f6530eb9ee433");d=sorted((a.keys()|b.keys()|g.keys())-{date(2021,4,2),date(2021,12,24)}); tz=ZoneInfo('America/New_York')
rows=[]
for i,j in zip(d,d[1:]):
 if all(k in a and k in b and k in g for k in (i,j)):
  rows.append((int(datetime.combine(j+timedelta(days=1), time(0),tz).timestamp()),np.log(a[j]/a[i]),np.log(b[j]/b[i]),np.log(g[j]/g[i]),(j-i).days))
pub,ar,br,gr,dur=np.array(rows).T;assert np.all(np.diff(pub)>0)
f=Path(sys.argv[3]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (t%3600==0).all()
O=t-3600;y=z['y'].astype(bool);p=z['cut'];cut=p>z['prior'];B=O>=1546300800
j=np.searchsorted(pub,O,side='right')-1; ii=np.maximum(j,0); age=(O-pub[ii])/86400
rank=np.full((len(pub),3),np.nan);changes=np.c_[ar,br,gr]
for k in range(20,len(pub)):
 rank[k]=(np.abs(changes[k-20:k])<np.abs(changes[k])).mean(axis=0)
power=rank[:,2]-np.maximum(rank[:,0],rank[:,1])
signal=np.sign(gr)*power
prev=np.r_[np.nan,signal[:-1]]
lag2=np.r_[np.nan,np.nan,signal[:-2]]
bend=signal-2*prev+lag2
chord=np.sign(signal)*np.minimum.reduce([np.abs(signal),np.abs(prev),np.abs(lag2)])*((signal*prev<0)&(prev*lag2<0))
E=(j>=22)&(age>=0)&(age<1);A=(t<1546300800)&E;S=B&E
a,b,g=ar[ii],br[ii],gr[ii];opp=a*b<0;agree=a*b>0;early=age<.5
lp=logit(np.clip(p,1e-10,1-1e-10))
mon=O.astype('datetime64[s]').astype('datetime64[M]')
groups=np.bincount(ii[A],minlength=len(pub))
W=1/groups[ii[A]]
assert abs(W.sum()-np.unique(ii[A]).size)<1e-6
def ba(q):return float(np.mean([(q[B&(y==v)]==v).mean() for v in (0,1)]))
def measure(q,pp):
 d=q!=cut;rp=B&d&(q==y);ha=B&d&(cut==y)
 rows=np.array([[sum(m&rp&(y==v))-sum(m&ha&(y==v)) for v in (0,1)]+[sum(m&(y==v)) for v in (0,1)] for k in np.unique(mon[B]) for m in [B&(mon==k)]])
 boot=rows[np.random.default_rng(42).integers(0,len(rows),(4096,len(rows)))].sum(1)
 return dict(ba=ba(q),brier=float(np.square(pp[B]-y[B]).mean()),repairs=int(rp.sum()),harms=int(ha.sum()),late_repairs=int(sum(rp&(~early))),late_harms=int(sum(ha&(~early))),p05_p95_pp=np.quantile(50*(boot[:,:2]/boot[:,2:]).sum(1),[.05,.95]).tolist())
out=dict(train=int(sum(A)),matched=int(sum(S)),monitor=int(sum(B)),late=int(sum(S&(~early))),pub_train=int(np.unique(ii[A]).size),pub_monitor=int(np.unique(ii[S]).size),base=measure(cut,p),arms={})
out['opposed_hours']=int(sum(S&opp));out['agreed_hours']=int(sum(S&agree))
out['opposed_publications']=int(np.unique(ii[S&opp]).size);out['agreed_publications']=int(np.unique(ii[S&agree]).size)
for name,x in [('age',[age-.5]),('linear_three',[signal[ii],prev[ii],lag2[ii]]),('curvature',[bend[ii]]),('alternation',[chord[ii]]),('linear_plus_turn',[signal[ii],prev[ii],lag2[ii],chord[ii]])]:
 x=np.column_stack(x);x=x/x[A].std(0)
 X=x[A];P=lp[A];Y=y[A]
 def loss(beta):
   l=P+X@beta
   return float(np.average(np.logaddexp(0,l)-Y*l,weights=W)+.01*(beta@beta)),X.T@((expit(l)-Y)*W)/W.sum()+.02*beta
 fit=minimize(loss,np.zeros(X.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-6
 pp=p.copy();pp[S]=expit(lp[S]+x[S]@fit.x)
 assert np.array_equal(pp[~S],p[~S]);out['arms'][name]=measure(pp>z['prior'],pp)
print(json.dumps(out))
