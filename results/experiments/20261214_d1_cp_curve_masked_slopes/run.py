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
f=Path(sys.argv[2]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="a5dd930f45cbdc8bb82392722f36228b61daf5152946eb6bfadb7ac6b4e13427"
holiday={k.date() for k in USFederalHolidayCalendar().holidays('2017-01-01','2022-01-10')};holiday.add(datetime(2021,6,18).date())
def work(d):return d.weekday()<5 and d not in holiday
tz=ZoneInfo("America/New_York")
def publish(d):
 for _ in range(2):
   d+=timedelta(days=1)
   while not work(d):d+=timedelta(days=1)
 return int(datetime.combine(d,time(13),tz).timestamp())
short=Path(sys.argv[3]);assert hashlib.sha256(short.read_bytes()).hexdigest()=="cc0e0f10de718d6235ffdb1ae8ea4e5d2df6387d72837da9b34c4513f0fdcdb8"
with short.open() as s:
 Q={r['date']:[float(r[k]) if r[k]!='.' else np.nan for k in ['RIFSPPFAAD30NB','RIFSPPNAAD30NB','RIFSPPAAAD30NB']] for r in csv.DictReader(s)}
rows=[];excluded=0
with f.open() as s:
 for r in csv.DictReader(s):
  d=datetime.fromisoformat(r['date']).date();assert 2017<=d.year<=2021
  if not work(d):
   excluded+=sum(r[k]!='.' for k in ['DCPF3M','DCPN3M','RIFSPPAAAD90NB'])
   continue
  v=[float(r[k]) if r[k]!='.' else np.nan for k in ['DCPF3M','DCPN3M','RIFSPPAAAD90NB']]
  rows.append([publish(d),*np.round(np.asarray(v)-np.asarray(Q[r["date"]]),8)])
rows=np.asarray(rows);P=rows[:,0];assert (np.diff(P)>0).all()
lp=logit(np.clip(p,1e-10,1-1e-10));M=O.astype('datetime64[s]').astype('datetime64[M]')
def ba(q):return float(np.mean([(q[B&(y==c)]==c).mean() for c in (0,1)]))
out=dict(monitor_n=int(sum(B)),base=ba(cut),holiday_numeric_cells=excluded,arms={});pred={}
def feat(offset):
 j=np.searchsorted(P+offset,O,side='right')-1;k=np.maximum(j,0);age=(O-P[k]-offset)/86400
 valid=(j>=0)&(age>=0)&(age<=3)
 F,N,D=rows[k,1:].T
 return valid,age,F,N,D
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
E,age,F,N,D=feat(0)
for name,x in [('financial',F),('nonfinancial',N),('asset_backed',D)]:
 K=E&np.isfinite(x)
 run(name+'_slope',x[:,None],K); run(name+'_inverse',(x<0).astype(float)[:,None],K);run(name+'_same_mask_age',(age-1)[:,None],K)
K=E&np.isfinite(F+N+D);x=np.c_[F,N,D]
run('three_slopes',x,K);run('three_inversions',(x<0).astype(float),K);run('three_same_mask_age',(age-1)[:,None],K)
print(json.dumps(out))
