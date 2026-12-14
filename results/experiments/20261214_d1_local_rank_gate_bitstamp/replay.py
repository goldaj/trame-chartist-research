import sys,gzip,csv,datetime as dt,json,hashlib
from pathlib import Path
from decimal import Decimal
import numpy as np
PINS={"ethusd-2018.json":"2aa1f38e2566710a5e97f59df331fd7b1f00d55f59c422cc933b274abe3261e4","ethusd-2019.json":"f4ada6dd9ca7b847d8b04ce91bb732572aef10b8bd14974fd3264ca7622488f2","ethbtc-ohlc-2018.json":"7c12a0cdb2455d8168cfa8f5544184b4fe3d09af573877a978c94fec3a4781a5","ethbtc-ohlc-2019.json":"6e392075683f2a11ccec009f9cf3c7a823dbb30927ed24dc75e11b8f25f9b01a","BTCUSD_bitstamp_1min_2018.csv.gz":"5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822","BTCUSD_bitstamp_1min_2019.csv.gz":"0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c"}
def check(f):
 h=hashlib.sha256(f.read_bytes()).hexdigest()
 assert h==PINS[f.name]
def dataset(path,y,pair):
 check(path)
 q=json.loads(path.read_bytes())['data'];assert q['pair']==pair
 out={}
 for r in q['ohlc']:
  o=int(r['timestamp']);d=dt.datetime.fromtimestamp(o,dt.timezone.utc)
  assert d.year==y and o%86400==0 and o not in out
  a,h,l,b=[Decimal(r[k]) for k in ('open','high','low','close')]
  assert 0<l<=min(a,b)<=max(a,b)<=h
  v=float(r['volume']);assert np.isfinite(v) and v>=0
  out[o]=(np.log([float(a),float(b)]),v)
 return out
PINS.update({"ethusd-2020.json":"08e90be96bc438f634979f93f6276078189d080108ab60b11a75519d65cb7014","ethusd-2021.json":"7fd57a7236dda65f3d269c718cccd1158f97e48cf2b05efa5468e3c4aa77460c","ethbtc-ohlc-2020.json":"19e6281284fb3ed6473440e18a028c181f3fde741e86b1ab7f6c9be39ba31082","ethbtc-ohlc-2021.json":"800e6bde1192e037401775cfdc09b8d24a7a561670fcbdc6cfbab9c9c2642a79","BTCUSD_bitstamp_1min_2020.csv.gz":"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532","BTCUSD_bitstamp_1min_2021.csv.gz":"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"})

from scipy.special import expit,logit
from scipy.optimize import minimize
Q={}
roots=list(map(Path,sys.argv[1:4]))
for y in [2018,2019,2020,2021]:
 e=dataset(roots[0]/f'ethusd-{y}.json',y,'ETH/USD')
 n=dataset(roots[1]/f'ethbtc-ohlc-{y}.json',y,'ETH/BTC')
 f=roots[2]/f'BTCUSD_bitstamp_1min_{y}.csv.gz';check(f);m={}
 with gzip.open(f,'rt') as z:
  for r in csv.DictReader(z):
   t=int(dt.datetime.fromisoformat(r['datetime_utc']).timestamp());assert t%60==0 and t not in m
   m[t]=float(r['open']),float(r['close'])
 for k in sorted(e.keys()&n.keys()):
  if all(u in m for u in range(k,k+86400,60)):
   b=np.log([m[k][0],m[k+86340][1]])
   Q[k]=[float(np.diff(e[k][0]-b)[0])*10000,float(np.diff(n[k][0])[0])*10000,e[k][1],n[k][1]]
f=Path(sys.argv[4]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (np.diff(t)>0).all()
O=t-86400;y=z['y'].astype(bool);p=z['additive'];prior=z['prior'];b=p>prior

X=[];C=[];I=[];s0=[];s7=[]
warmvol=np.array([v[2:] for k,v in sorted(Q.items()) if k<1577836800])
u0,u1=[np.sort(warmvol[:,j]) for j in [0,1]]
assert len(warmvol)==730
def shape(a):
 s=np.sign(a);return [float(s.mean()),float(a.sum()/abs(a).sum()) if abs(a).sum()>1e-10 else 0.]
def ratio(x,y):
 return float(np.mean(np.searchsorted(u1,y,side='right')/len(u1)-np.searchsorted(u0,x,side='right')/len(u0)))
for j,o in enumerate(O):
 v=int(o)-2*86400
 ts=range(v-13*86400,v+86400,86400)
 if any(k not in Q for k in ts):continue
 a,u,e,n=np.array([Q[k] for k in ts]).T
 I.append(j);X.append(np.r_[shape(a[-3:]),shape(a[-7:])]);C.append(np.r_[shape(u[-3:]),shape(u[-7:])])
 s0.append(ratio(e[-7:],n[-7:]));s7.append(ratio(e[:7],n[:7]))
I=np.array(I);tr=t[I]<1577836800;mo=O[I]>=1577836800;mons=O>=1577836800
assert tr.sum()+mo.sum()<=len(I)
off=logit(np.clip(p,1e-10,1-1e-10));month=O.astype('datetime64[s]').astype('datetime64[M]')
def metrics(prob,w):
 q=prob>prior;d=b!=q;fix=d&(b!=y);breaks=d&(b==y)
 cnt=lambda a:np.array([np.sum(w&a&(y==c)) for c in [0,1]])
 den=cnt(np.ones(len(t),bool));cb=cnt(q==y)
 B=np.array([[np.sum(m&(y==c)&fix)-np.sum(m&(y==c)&breaks) for c in [0,1]]+[np.sum(m&(y==c)) for c in [0,1]] for k in np.unique(month[w]) for m in [w&(month==k)]])
 a=B[np.random.default_rng(42).integers(0,len(B),(4096,len(B)))].sum(1)
 return dict(ba=float((cb/den).mean()),brier=float(np.square(prob[w]-y[w]).mean()),repairs=int((w&fix).sum()),harms=int((w&breaks).sum()),min95=float(np.quantile(50*(a[:,:2]/a[:,2:]).sum(1),.05)))
w={'both':mons,'2020':mons&(O<1609459200),'2021':O>=1609459200}
out=dict(train=int(tr.sum()),monitor=int(mons.sum()),matched=int(mo.sum()),base={k:metrics(p,g) for k,g in w.items()},arms={},pins=PINS)

S0=np.array(s0);S7=np.array(s7);threshold=float(np.median(S0[tr]))
models=[]
for Z in [X,C]:
 Z=np.array(Z);u=Z[tr].mean(0);v=Z[tr].std(0)
 keep=np.ptp(Z[tr],axis=0)>0;assert keep.any();Z=(Z[:,keep]-u[keep])/v[keep]
 T=Z[tr];P=off[I[tr]];Y=y[I[tr]]
 def loss(c):
  l=P+T@c
  return float(np.mean(np.logaddexp(0,l)-Y*l)+.03*(c@c)),T.T@(expit(l)-Y)/len(Y)+.06*c
 fit=minimize(loss,np.zeros(Z.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-6
 models.append(Z@fit.x)
im,na=models
fresh=S0>=threshold;lag=S7>=threshold
out['threshold']=threshold
out['gate_activations']={k:[int(np.sum(mask[I]&mo&sel)) for sel in [fresh,lag]] for k,mask in w.items()}

from bisect import bisect_left,bisect_right
def interval(k,j):
 h=range(k-28*86400,k,86400)
 if any(t not in Q for t in h):return None
 z=sorted(Q[t][j] for t in h);v=Q[k][j]
 return np.array([bisect_left(z,v),bisect_right(z,v)])/len(z)
local=np.zeros((len(I),3));known=np.zeros(len(I),bool)
for j in np.flatnonzero(mo):
 v=int(O[I[j]])-2*86400
 pts=[]
 for k in range(v-6*86400,v+86400,86400):
  a=interval(k,2);b0=interval(k,3)
  if a is None or b0 is None:break
  pts.append([b0[0]-a[1],b0[1]-a[0]])
 if len(pts)!=7:continue
 pts=np.array(pts);local[j]=[pts.mean(),pts[:,0].mean(),pts[-1].mean()]
 known[j]=True
eligible=known&mo
out['matched_local']=int(eligible.sum())
G=local[:,0]>=0;R=local[:,1]>0;L=local[:,2]>=0
out['picked_local']={k:[int(np.sum(mask[I]&eligible&sel)) for sel in [fresh,G,R,L]] for k,mask in w.items()}
out['actual_switches_vs_crossed']={}
for name,delta in [('implied',im),('native',na),('equal',(im+na)/2),('fixed_train',np.where(fresh,na,im)),('local_mid',np.where(G,na,im)),('local_robust',np.where(R,na,im)),('local_last',np.where(L,na,im))]:
 prob=p.copy();prob[I[eligible]]=expit(off[I[eligible]]+delta[eligible])
 out['arms'][name]={k:metrics(prob,g) for k,g in w.items()}
 out['actual_switches_vs_crossed'][name]=int(np.sum((prob[I[eligible]]>prior[I[eligible]])!=(expit(off[I[eligible]]+im[eligible])>prior[I[eligible]])))
out['between_models_decisions']=int(np.sum((expit(off[I[eligible]]+im[eligible])>prior[I[eligible]])!=(expit(off[I[eligible]]+na[eligible])>prior[I[eligible]])))
print(json.dumps(out))

