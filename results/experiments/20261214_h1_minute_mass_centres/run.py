import numpy as np,sys,json,hashlib
from pathlib import Path
from scipy.special import expit,logit
from scipy.optimize import minimize
f=Path(sys.argv[1]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (t%3600==0).all() and (np.diff(t)>0).all()
O=t-3600;y=z['y'].astype(bool);p=z['cut'];prior=z['prior'];base=p>prior
import csv,gzip,math
from datetime import datetime
root=Path(sys.argv[2]); G={}
for year,hs in {2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}.items():
 f=root/f'BTCUSD_bitstamp_1min_{year}.csv.gz';assert hashlib.sha256(f.read_bytes()).hexdigest()==hs
 with gzip.open(f,'rt') as s:
    for r in csv.DictReader(s):
      d=datetime.fromisoformat(r['datetime_utc']);assert d.year==year
      k=int(d.timestamp())
      if k+60>=1640995200:continue
      assert k%60==0
      hr=k-k%3600
      G.setdefault(hr,[]).append((k,float(r['open']),float(r['close'])))
P={}
for hr,seq in G.items():
 if len(seq)==60 and all(k==hr+60*j for j,(k,_,__) in enumerate(seq)):
   qprice=np.array([seq[0][1]]+[r[2] for r in seq]);assert min(qprice)>0
   P[hr]=np.diff(np.log(qprice))
F=[];I=[]
for j,o in enumerate(O):
 k=int(o)-7200
 if k not in P or k-3600 not in P:continue
 scale=np.linalg.norm(P[k-3600])
 if not scale:continue
 assert k+3600==o-3600
 I.append(j);F.append(P[k]/scale)
F=np.asarray(F);I=np.asarray(I);ok=np.zeros(len(O),bool);ok[I]=True
K=1609459200
B=(O>=K);A=(t<K)&ok;S=B&ok
def ba(q):return float(np.mean([(q[B&(y==v)]==v).mean() for v in (0,1)]))
def measure(q,pp):
 d=q!=base;rp=B&d&(q==y);ha=B&d&(base==y)
 mon=O.astype('datetime64[s]').astype('datetime64[M]')
 rows=np.array([[sum(m&rp&(y==v))-sum(m&ha&(y==v)) for v in (0,1)]+[sum(m&(y==v)) for v in (0,1)] for k in np.unique(mon[B]) for m in [B&(mon==k)]])
 b=rows[np.random.default_rng(42).integers(0,len(rows),(4096,len(rows)))].sum(1)
 return dict(ba=ba(q),brier=float(np.square(pp[B]-y[B]).mean()),repairs=int(rp.sum()),harms=int(ha.sum()),p05_p95_pp=np.quantile(50*(b[:,:2]/b[:,2:]).sum(1),[.05,.95]).tolist())
out=dict(train=int(sum(A)),matched=int(sum(S)),monitor=int(sum(B)),base=measure(base,p),arms={})
lp=logit(np.clip(p,1e-10,1-1e-10))
def arms(z):
 tt=np.linspace(-1,1,z.shape[1])
 up=np.clip(z,0,None);dn=np.clip(-z,0,None)
 def div(x,d):return np.divide(x,d,out=np.zeros_like(x),where=d!=0)
 return np.c_[z.sum(1),np.abs(z).sum(1),np.linalg.norm(z,axis=1)],np.c_[z[:,30:].sum(1)-z[:,:30].sum(1),np.abs(z[:,30:]).sum(1)-np.abs(z[:,:30]).sum(1)],np.c_[div(up@tt,up.sum(1)),div(dn@tt,dn.sum(1))]
X,H,C=arms(F)
sh=np.vstack([np.random.default_rng(int(O[z])//3600+3289).permutation(v) for z,v in zip(I,F)])
xx,hh,cc=arms(sh);assert np.allclose(xx,X)
def fill(v):
 z=np.zeros((len(t),v.shape[1]));z[I]=v;return z
out['position_change_rate']=float(np.mean(np.any(np.abs(cc-C)>1e-8,axis=1)))
decisions={}
for name,x in [('net_mass',fill(X)),('half_hour',fill(np.c_[X,H])),('centres',fill(np.c_[X,C])),('shuffle_centres',fill(np.c_[X,cc]))]:
 x=x/x[A].std(0)
 X=x[A];P=lp[A];Y=y[A]
 def loss(beta):
   l=P+X@beta
   return float(np.mean(np.logaddexp(0,l)-Y*l)+.01*(beta@beta)),X.T@(expit(l)-Y)/len(Y)+.02*beta
 fit=minimize(loss,np.zeros(X.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-6
 pp=p.copy();pp[S]=expit(lp[S]+x[S]@fit.x)
 assert np.array_equal(pp[~S],p[~S])
 out['arms'][name]=measure(pp>prior,pp)|{'coef':fit.x.tolist()}
 decisions[name]=pp>prior
out['different_centres_vs_histogram']=int(sum(B&(decisions['centres']!=decisions['net_mass'])))
print(json.dumps(out))
