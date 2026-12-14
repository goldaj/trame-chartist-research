import numpy as np,sys,json,hashlib,csv
from pathlib import Path
from datetime import datetime,time,timedelta
from zoneinfo import ZoneInfo
from pandas.tseries.holiday import USFederalHolidayCalendar
from scipy.special import expit,logit
from scipy.optimize import minimize
f=Path(sys.argv[1]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (t%3600==0).all()
O=t-3600;y=z['y'].astype(bool);p=z['cut'];cut=p>z['prior'];B=O>=1546300800
f=Path(sys.argv[2]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="a5dd930f45cbdc8bb82392722f36228b61daf5152946eb6bfadb7ac6b4e13427"
holiday={k.date() for k in USFederalHolidayCalendar().holidays('2017-01-01','2022-01-10')};holiday.add(datetime(2021,6,18).date())
def work(d):return d.weekday()<5 and d not in holiday
tz=ZoneInfo("America/New_York")
def publish(d,n,clock):
 for _ in range(n):
    d+=timedelta(days=1)
    while not work(d):d+=timedelta(days=1)
 if d==datetime(2020,6,22).date():return np.nan
 at=time(13) if clock=='conservative' or (clock=='nominal' and d>=datetime(2020,6,5).date()) else time(9,45)
 return int(datetime.combine(d,at,tz).timestamp())
rows=[]
with f.open() as s:
 for r in csv.DictReader(s):
  d=datetime.fromisoformat(r['date']).date();assert 2017<=d.year<=2021
  if not work(d):continue
  x,y1=(float(r[k]) if r[k]!='.' else np.nan for k in ['DCPF3M','DCPN3M'])
  rows.append([d.toordinal(),publish(d,1,'nominal'),publish(d,1,'fixedEarly'),publish(d,2,'conservative'),x-y1])
rows=np.asarray(rows);CC={}
for i,name in enumerate(('nominal','fixed_early','conservative'),1):
 all=rows[np.isfinite(rows[:,i])];P=all[:,i];assert (np.diff(P)>0).all()
 ix=np.searchsorted(P,O,side='right')-1;k=np.maximum(ix,0);age=(O-P[k])/86400
 valid=(ix>=0)&(age>=0)&(age<1)&np.isfinite(all[k,4])
 CC[name]=valid,age,all[k,0],all[k,4]
lp=logit(np.clip(p,1e-10,1-1e-10));M=O.astype('datetime64[s]').astype('datetime64[M]')
def ba(q):return float(np.mean([(q[B&(y==c)]==c).mean() for c in (0,1)]))
out=dict(monitor_n=int(sum(B)),base=ba(cut),arms={});pred={}
def run(name,X,eligible):
 A=(t<1546300800)&eligible;J=B&eligible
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
common=np.logical_and.reduce([k[0] for k in CC.values()])
out['candidate_origin_counts']={n:int(sum(k[0]&B)) for n,k in CC.items()}
out['candidate_clock_contrasts']={}
a=CC['nominal']
for name,v in CC.items():
 out['candidate_clock_contrasts'][name]={'changed_observation':int(sum(B&common&(v[2]!=a[2]))),'opposite_spread':int(sum(B&common&(v[3]*a[3]<0)))}
 run(name,v[3][:,None],common)
run('age_only',(a[1]-.5)[:,None],common)
print(json.dumps(out))
