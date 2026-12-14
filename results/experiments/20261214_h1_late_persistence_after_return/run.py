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
def fit_features(z):
 k=np.cumsum(z,axis=1); over=np.abs(k)>=1.; hit=over.any(1); ix=over.argmax(1)
 direction=np.where(hit,np.sign(k[np.arange(len(k)),ix]),0)
 ret=(np.abs(k)<=.5)&(np.arange(60)[None,:]>ix[:,None])&hit[:,None]
 confirmed=ret.any(1);ri=ret.argmax(1)
 valid=confirmed&(ri>=10)&(ri<=49)
 prev=np.arange(60)[None,:]-ri[:,None]
 inside=(np.abs(k)<=.5)
 pre=np.sum(inside&(prev>=-10)&(prev<0),axis=1)/10
 post=np.sum(inside&(prev>0)&(prev<=10),axis=1)/10
 return np.column_stack([k[:,-1],k.min(1),k.max(1),direction,np.where(hit,(1+ix)/60,0),np.where(confirmed,ri-ix,0)/60,pre,pre*direction,post,post*direction,valid])
real=np.zeros((len(O),11));real[I]=fit_features(F)
admit=real[:,-1].astype(bool)
S=S&admit;A=A&admit
out.update(train=int(sum(A)),matched=int(sum(S)),post_avg=float(real[S,8].mean()),pre_avg=float(real[S,6].mean()))
decisions={}
for name,x in [('net_extrema',real[:,:3]),('return',real[:,:6]),('before',real[:,:8]),('after',np.c_[real[:,:6],real[:,8:10]])]:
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
out['different_after_vs_return']=int(sum(B&(decisions['after']!=decisions['return'])))
print(json.dumps(out))
