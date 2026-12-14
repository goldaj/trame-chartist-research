import csv,sys,hashlib,json
from pathlib import Path
from datetime import date,datetime,time,timedelta
from zoneinfo import ZoneInfo
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import minimize
f,pf=map(Path,sys.argv[1:])
assert hashlib.sha256(f.read_bytes()).hexdigest()=="6c5d3bdb0559be440f484e2650227e067df1e7ba1d25baf245ba30048744c808"
day=lambda s,lag=0:int(datetime.combine(date.fromisoformat(s)+timedelta(days=lag),time(0),ZoneInfo('America/New_York')).timestamp())//3600
rows=list(csv.DictReader(f.open()))
assert len(rows)==439 and all(2017<=date.fromisoformat(r['vintage']).year<=2021 for r in rows)
data=[];last=None
for r in rows:
 v=day(r['vintage']);o0=day(r['latest_observation']);assert 0<=v-o0<=11*24+1
 if last is not None and r['revision'] and r['delta_7']:
  data.append((day(r['vintage'],1),float(r['level']),float(r['delta_7']),float(r['revision']),o0,last))
 last=float(r['level'])
arr=np.array(data);assert np.all(np.diff(arr[:,0])>0)
assert hashlib.sha256(pf.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
z=np.load(pf);t=z['t'];assert (t<1640995200).all()
o=t//3600-1
i=np.searchsorted(arr[:,0],o,side='right')-1
assert np.all(arr[i[i>=0],0]<=o[i>=0])
age=o-arr[i,0]; ok=((i>=0)&(age<=10*24))
p=z['cut'];s=z['prior'];B=p>s;y=z['y'].astype(bool);l=logit(np.clip(p,1e-8,1-1e-8))
T=(t<1577836800)&ok
groupn=np.bincount(i[T],minlength=len(arr))
tw=1/groupn[i[T]];tw/=tw.sum()
months=o.astype('datetime64[h]').astype('datetime64[M]')
def eval(q,p1,w):
 b=q!=B;f=w&b&(q==y);h=w&b&(q!=y)
 Z=np.array([[sum(j&f&(y==c))-sum(j&h&(y==c)) for c in (0,1)]+[sum(j&(y==c)) for c in (0,1)] for k in np.unique(months[w]) for j in [w&(months==k)]])
 R=Z[np.random.default_rng(42).integers(0,len(Z),(4096,len(Z)))].sum(1); R=R[(R[:,2:]>0).all(1)]
 return dict(n=int(w.sum()),covered=int(sum(w&ok)),episodes=len(np.unique(i[w&ok])),ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),brier=float(np.square(p1[w]-y[w]).mean()),repairs=int(f.sum()),harms=int(h.sum()),q05_delta_pp=float(np.quantile(50*(R[:,:2]/R[:,2:]).sum(1),.05)))
out={'train_episodes':int(sum(groupn>0))}
for name, raw in [('base',None),('level',arr[i,1]),('delta7',arr[i,2]),('revision',arr[i,3]),('age',age),('obs_age',o-arr[i,4]),('level_lag',arr[i,5])]:
 pp=p.copy()
 if raw is not None:
  avg=np.dot(tw,raw[T]); sd=np.sqrt(np.dot(tw,np.square(raw[T]-avg)))
  X=(raw-avg)/sd
  def loss(c):
   u=l[T]+X[T]*c[0]
   return float(np.dot(tw,np.logaddexp(0,u)-u*y[T])+.03*c@c),np.array([np.dot(tw*X[T],expit(u)-y[T])+.06*c[0]])
  f=minimize(loss,[0],method='BFGS',jac=True,tol=1e-8);assert f.success or np.linalg.norm(f.jac)<1e-7
  pp[ok]=expit(l[ok]+X[ok]*f.x[0])
 q=pp>s;out[name]={}
 for yr,a,b in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
  w=(o>=a//3600)&(o<b//3600)
  out[name][yr]=eval(q,pp,w)
print(json.dumps(out))
