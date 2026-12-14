import sys,gzip,csv,datetime as dt,json,hashlib
from pathlib import Path
from decimal import Decimal
import numpy as np
PINS={"ethusd-2018.json":"2aa1f38e2566710a5e97f59df331fd7b1f00d55f59c422cc933b274abe3261e4","ethusd-2019.json":"f4ada6dd9ca7b847d8b04ce91bb732572aef10b8bd14974fd3264ca7622488f2","ethbtc-ohlc-2018.json":"7c12a0cdb2455d8168cfa8f5544184b4fe3d09af573877a978c94fec3a4781a5","ethbtc-ohlc-2019.json":"6e392075683f2a11ccec009f9cf3c7a823dbb30927ed24dc75e11b8f25f9b01a","BTCUSD_bitstamp_1min_2018.csv.gz":"5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822","BTCUSD_bitstamp_1min_2019.csv.gz":"0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c"}
def check(f):
 h=hashlib.sha256(f.read_bytes()).hexdigest()
 assert h==PINS[f.name]
PINS.update({"ethusd-2020.json":"08e90be96bc438f634979f93f6276078189d080108ab60b11a75519d65cb7014","ethusd-2021.json":"7fd57a7236dda65f3d269c718cccd1158f97e48cf2b05efa5468e3c4aa77460c","ethbtc-ohlc-2020.json":"19e6281284fb3ed6473440e18a028c181f3fde741e86b1ab7f6c9be39ba31082","ethbtc-ohlc-2021.json":"800e6bde1192e037401775cfdc09b8d24a7a561670fcbdc6cfbab9c9c2642a79","BTCUSD_bitstamp_1min_2020.csv.gz":"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532","BTCUSD_bitstamp_1min_2021.csv.gz":"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"})


PINS['BTCUSD_bitstamp_1min_2017.csv.gz']='4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e'
ep=Path(sys.argv[1]);assert hashlib.sha256(ep.read_bytes()).hexdigest()=="ab55abf2dda752d2f94943d5ed4aa1c329cf87247e53770176f80d5bf932b734"
eth={}
for line in ep.read_text().splitlines():
 q=line.split(',');t0=int(q[0]);assert t0<1640995200 and t0%3600==0
 if t0<1483228800:continue
 eth[t0]=float(np.log(float(q[4])/float(q[1])))
btc={}
for yy in range(2017,2022):
 ff=Path(sys.argv[2])/f"BTCUSD_bitstamp_1min_{yy}.csv.gz";check(ff)
 prev=None;gg={}
 with gzip.open(ff,'rt') as h:
  head0=h.readline();assert head0.startswith('datetime_utc,open,')
  for l in h:
   t0,o,hi,lo,c,v=l.strip().split(',')
   d=dt.datetime.fromisoformat(t0);assert d.utcoffset()==dt.timedelta(0) and d.second==0 and d.year==yy
   tm=int(d.timestamp());assert prev is None or prev<tm;prev=tm
   k=tm-tm%3600;o=float(o);c=float(c)
   assert 0<float(lo)<=min(o,c)<=max(o,c)<=float(hi)
   if k not in gg:gg[k]=[o,c,1]
   else:gg[k][1]=c;gg[k][2]+=1
 for k,(o,c,n) in gg.items():
  if n==60:btc[k]=float(np.log(c/o))
from scipy.special import expit,logit
from scipy.optimize import minimize
f=Path(sys.argv[3]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (np.diff(t)>0).all()
O=t-3600;y=z['y'].astype(bool);p=z['cut'];prior=z['prior'];b=p>prior


kfile=Path(sys.argv[4]);PINS['XBTUSD_60']='ecf2d49b2de59bf6fa53685f0501abda12d216f5821fc848b6519958e8628ee2'
assert hashlib.sha256(kfile.read_bytes()).hexdigest()==PINS['XBTUSD_60']
kbtc={}
for line in kfile.read_text().splitlines():
 q=line.split(',');t0=int(q[0]);assert t0%3600==0 and t0<1640995200
 if t0<1483228800:continue
 kbtc[t0]=float(np.log(float(q[4])/float(q[1])))
A={k:np.sign([btc[k],eth[k]]).astype(int) for k in (btc.keys()&eth.keys())}
B={k:np.sign([kbtc[k],eth[k]]).astype(int) for k in (kbtc.keys()&eth.keys())}
X=[[],[]];C=[[],[]];I=[]
def pulse_features(u):
 return np.r_[(u[-6:]==1).mean(0),(u[-6:]==-1).mean(0),(u==1).mean(0),(u==-1).mean(0)]
def together(u,v):
 def ab(g):
  return [(g==1).mean(),(g==-1).mean()]
 g=u*v
 return np.array(ab(g[-6:])+ab(g))
for j,o in enumerate(O):
 v=int(o)-7200;ts=range(v-24*3600,v+3600,3600)
 if any(k not in A or k not in B for k in ts):continue
 I.append(j)
 for k,P in enumerate([A,B]):
  z=np.array([P[k] for k in ts]);u=np.where(z[:-1]!=z[1:],z[1:],0)
  X[k].append(np.r_[pulse_features(u),z[-1]])
  a,b0=u.T;C[k].append(together(a,b0))
I=np.array(I);mo=O[I]>=1577836800
off=logit(np.clip(p,1e-10,1-1e-10));month=O.astype('datetime64[s]').astype('datetime64[M]')

def metrics(prob,w):
 windows=np.unique(month[w]);weight=np.array([np.sum(w&(y==c)) for c in [0,1]])
 q=prob>prior;d=b!=q;fix=d&(b!=y);breaks=d&(b==y)
 cb=np.array([np.sum(w&(q==y)&(y==c)) for c in [0,1]])
 B=np.array([[np.sum(m&(y==c)&fix)-np.sum(m&(y==c)&breaks) for c in [0,1]]+[np.sum(m&(y==c)) for c in [0,1]] for k in windows for m in [w&(month==k)]])
 a=B[np.random.default_rng(42).integers(0,len(B),(4096,len(B)))].sum(1)
 return dict(ba=float((cb/weight).mean()),brier=float(np.square(prob[w]-y[w]).mean()),repairs=int((w&fix).sum()),harms=int((w&breaks).sum()),min95=float(np.quantile(50*(a[:,:2]/a[:,2:]).sum(1),.05)))

w={'both':O>=1577836800,'2020':(O>=1577836800)&(O<1609459200),'2021':O>=1609459200}
out=dict(raw_btc_hours=len(btc),raw_eth_hours=len(eth),monitor=int(w['both'].sum()),matched=int(mo.sum()),base={k:metrics(p,g) for k,g in w.items()},arms={},pins=PINS)
pred={}
for train in ['2019']:
 tr=(t[I]<1577836800)&(O[I]>=1546300800 if train=='2019' else O[I]>=1483228800)
 out[train+'_train_n']=int(tr.sum())
 for name,Q in [('KRA_sync',np.c_[X[1],C[1]])]:
  Z=np.array(Q);u=Z[tr].mean(0);v=Z[tr].std(0);k=np.ptp(Z[tr],axis=0)>0;assert k.any();Z=(Z[:,k]-u[k])/v[k]
  T=Z[tr];P=off[I[tr]];Y=y[I[tr]]
  def loss(c):
   l=P+T@c
   return float(np.mean(np.logaddexp(0,l)-Y*l)+.03*(c@c)),T.T@(expit(l)-Y)/len(Y)+.06*c
  f=minimize(loss,np.zeros(Z.shape[1]),method='BFGS',jac=True,tol=1e-8)
  assert f.success or np.linalg.norm(f.jac)<1e-6
  prob=p.copy();prob[I[mo]]=expit(off[I[mo]]+Z[mo]@f.x)
  out['arms'][train+'_'+name]={k:metrics(prob,g) for k,g in w.items()}
  pred[train+'_'+name]=prob>prior

v0=np.array([[(A[k][0]==B[k][0]) for k in range(int(O[j])-25*3600,int(O[j])-3600,3600)] for j in I])
for name,keep in [('last',v0[:,-1]),('last_and_22',v0[:,-1]&(v0.sum(1)>=22))]:
 held=np.zeros(len(O),bool);held[I]=keep
 q=p.copy();q[held]=prob[held]
 out['arms'][name]={k:metrics(q,m) for k,m in w.items()}
 for key,m in w.items():
  g=m&(b!=(prob>prior)); dd=g&held
  monthside=[np.flatnonzero(g&(month==mm)&(b==cl)) for mm in np.unique(month[m]) for cl in (False,True)]
  cw=np.where(y,0.5/sum(m&y),0.5/sum(m&~y)); v=np.where(b!=y,cw,-cw)
  rng=np.random.default_rng(16); control=np.zeros(512)
  for inds in monthside:
   n=sum(dd[inds])
   if n:
    control+=np.fromiter((v[rng.choice(inds,n,replace=False)].sum() for j in range(len(control))),float,len(control))
  out['arms'][name][key].update(covered=int(sum(held&m)),control_net_pp=np.quantile(control*100,[.05,.5,.95]).tolist())
print(json.dumps(out))
