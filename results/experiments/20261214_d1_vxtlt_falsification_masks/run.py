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
d=sorted(a.keys()|b.keys()); tz=ZoneInfo('America/New_York')
rows=[]
for i,j in zip(d,d[1:]):
 if all(k in a and k in b for k in (i,j)):
  rows.append((int(datetime.combine(j+timedelta(days=1), time(0),tz).timestamp()),np.log(a[j]/a[i]),np.log(b[j]/b[i]),(j-i).days))
pub,ar,br,dur=np.array(rows).T;assert len(rows)==1250
f=Path(sys.argv[3]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (t%86400==0).all()
O=t-86400;y=z['y'].astype(bool);p=z['additive'];cut=p>z['prior'];B=O>=1577836800
j=np.searchsorted(pub,O,side='right')-1; ii=np.maximum(j,0); age=(O-pub[ii])/86400
E=(j>=0)&(age>=0)&(age<=3);A=(t<1577836800)&E;S=B&E
a,b,g=ar[ii],br[ii],dur[ii];dif=a-b;opp=a*b<0
lp=logit(np.clip(p,1e-10,1-1e-10))
mon=O.astype('datetime64[s]').astype('datetime64[M]')
def ba(q):return float(np.mean([(q[B&(y==v)]==v).mean() for v in (0,1)]))
def measure(q,pp):
 d=q!=cut;rp=B&d&(q==y);ha=B&d&(cut==y)
 rows=np.array([[sum(m&rp&(y==v))-sum(m&ha&(y==v)) for v in (0,1)]+[sum(m&(y==v)) for v in (0,1)] for k in np.unique(mon[B]) for m in [B&(mon==k)]])
 boot=rows[np.random.default_rng(42).integers(0,len(rows),(4096,len(rows)))].sum(1)
 return dict(ba=ba(q),brier=float(np.square(pp[B]-y[B]).mean()),repairs=int(rp.sum()),harms=int(ha.sum()),stale_repairs=int(sum(rp&(age>=1))),stale_harms=int(sum(ha&(age>=1))),p05_p95_pp=np.quantile(50*(boot[:,:2]/boot[:,2:]).sum(1),[.05,.95]).tolist())
w=(y!=cut); active=S&opp
wt=.5/np.bincount(y[B].astype(int),minlength=2)[y.astype(int)]
v=wt*w
real=float(v[active].sum())
rng=np.random.default_rng(42)
samples=[];g2=[];sizes=[]
for m in np.unique(mon[S]):
 for h in (False,True):
    for k in (False,True):
       z=np.flatnonzero(S&(mon==m)&(cut==h)&((age>=1)==k))
       if len(z):samples.append((z,sum(active[z])))
# Form blocks by publication and MONITOR month; retain matched reuse sizes.
for m in np.unique(mon[S]):
 for size in (1,2,3):
    units=[]
    for ix in np.unique(ii[S&(mon==m)]):
      z=np.flatnonzero(S&(mon==m)&(ii==ix))
      if len(z)==size:units.append(z)
    if units:
       flags=np.array([active[z].all() for z in units]);vals=np.array([sum(v[z]) for z in units])
       assert all(active[z].all() or not active[z].any() for z in units)
       g2.append((vals,int(sum(flags))));sizes.append((size,int(sum(flags))))
assert sum(n for _,n in samples)==sum(active)
assert sum(size*n for size,n in sizes)==sum(active)
d0=np.zeros(4096);d1=np.zeros(4096)
for i in range(len(d0)):
 d0[i]=sum(sum(v[rng.choice(z,n,replace=False)]) for z,n in samples)
 d1[i]=sum(sum(rng.choice(vals,n,replace=False)) for vals,n in g2)
wp=.5/np.bincount(y[A].astype(int),minlength=2)[y.astype(int)]
p1=cut.copy(); pr={}
for h in (False,True):
 k=A&opp&(cut==h)
 rate=float(wp[k&w].sum()/wp[k].sum());loaded=sum(k)>=20 and rate>.55
 if loaded:p1[active&(cut==h)]=h^True
 pr[str(h)]=[int(sum(k)),rate,bool(loaded)]
out=dict(train=int(sum(A)),matched=int(sum(S)),monitor=int(sum(B)),base=ba(cut),active=int(sum(active)),wrong=int(sum(w&active)),perfect=ba(cut)+real, controls=[dict(q=np.quantile(ba(cut)+a,[.05,.5,.95]).tolist(),proportion_ge=float(np.mean(a>=real-1e-12))) for a in (d0,d1)],causal=measure(p1,p),train_state=pr)
out['causal'].pop('brier')
print(json.dumps(out))
