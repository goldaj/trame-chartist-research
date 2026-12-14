import sys,hashlib,json
from pathlib import Path
import numpy as np
PINS={'ETHUSD_60':'ab55abf2dda752d2f94943d5ed4aa1c329cf87247e53770176f80d5bf932b734','XBTUSD_60':'ecf2d49b2de59bf6fa53685f0501abda12d216f5821fc848b6519958e8628ee2'}
def load(path,h):
 p=Path(path);assert hashlib.sha256(p.read_bytes()).hexdigest()==h
 tape={}
 for x in p.read_text().splitlines():
  q=x.split(',');t0=int(q[0]);assert t0%3600==0 and t0<1640995200
  if t0<1483228800:continue
  tape[t0]=float(np.log(float(q[4])/float(q[1])))
 return tape
btc=load(sys.argv[1],PINS['XBTUSD_60']);eth=load(sys.argv[2],PINS['ETHUSD_60'])
from scipy.special import expit,logit
from scipy.optimize import minimize
f=Path(sys.argv[3]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (np.diff(t)>0).all()
O=t-86400;y=z['y'].astype(bool);p=z['additive'];prior=z['prior'];b=p>prior

S={k:np.sign([btc[k],eth[k]]).astype(int) for k in (btc.keys()&eth.keys())}
X=[];C=[];D=[];E=[];I=[]
def pulse_features(u):
 return np.r_[(u[-6:]==1).mean(0),(u[-6:]==-1).mean(0),(u==1).mean(0),(u==-1).mean(0)]
def together(u,v):
 def ab(g):
  return [(g==1).mean(),(g==-1).mean()]
 g=u*v
 return np.array(ab(g[-6:])+ab(g))
for j,o in enumerate(O):
 v=int(o)-7200
 ts=range(v-24*3600,v+3600,3600)
 if any(k not in S for k in ts):continue
 z=np.array([S[k] for k in ts])
 u=np.where(z[:-1]!=z[1:],z[1:],0)
 I.append(j);X.append(np.r_[pulse_features(u),z[-1]])
 a,b0=u.T
 C.append(together(a,b0));D.append(together(a,np.roll(b0,12)));E.append(together(a,np.roll(b0,3)))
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
for train in ['2019','2017_19']:
 tr=(t[I]<1577836800)&(O[I]>=1546300800 if train=='2019' else O[I]>=1483228800)
 out[train+'_train_n']=int(tr.sum())
 for name,Q in [('separate',X),('sync',np.c_[X,C]),('shift12',np.c_[X,D])]:
  Z=np.array(Q);u=Z[tr].mean(0);v=Z[tr].std(0);k=np.ptp(Z[tr],axis=0)>0;assert k.any();Z=(Z[:,k]-u[k])/v[k]
  T=Z[tr];P=off[I[tr]];Y=y[I[tr]]
  def loss(c):
   l=P+T@c
   return float(np.mean(np.logaddexp(0,l)-Y*l)+.03*(c@c)),T.T@(expit(l)-Y)/len(Y)+.06*c
  f=minimize(loss,np.zeros(Z.shape[1]),method='BFGS',jac=True,tol=1e-8)
  assert f.success or np.linalg.norm(f.jac)<1e-6
  prob=p.copy();prob[I[mo]]=expit(off[I[mo]]+Z[mo]@f.x)
  out['arms'][train+'_'+name]={k:metrics(prob,g) for k,g in w.items()}
print(json.dumps(out))

