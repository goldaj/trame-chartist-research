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
def motif(k):
 v=P[k][-30:]>0
 return np.array([np.mean(v[h:]==v[:-h]) for h in (3,5)])
def stable(k):
 a,b=motif(k-3600),motif(k-7200)
 i=int(a.argmin())
 return i==int(b.argmin()) and a[i]<=.45 and b[i]<=.45
F=[];I=[];C=[];L=[]
for j,o in enumerate(O):
 k=int(o)-7200
 if any(k-i*3600 not in P for i in (0,1,2,25,26)):continue
 assert k+3600==o-3600
 I.append(j);F.append(P[k][-30:]>0);C.append(stable(k));L.append(stable(k-86400))
C=np.asarray(C);L=np.asarray(L)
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
from collections import Counter
from scipy.sparse import csr_matrix
Z=F.copy();Z[:,1:-1]=np.where(F[:,:-2]==F[:,2:],F[:,:-2],F[:,1:-1])
out['filter_modified_rate']=float(np.mean(F[S[I]]!=Z[S[I]]))
def key(v,arm):
 if arm=='fixed':return v[-1-np.array([0,1,2,3,4,6,8,11,15])] @ (1<<np.arange(9))
 left=np.r_[0,np.flatnonzero(v[1:]!=v[:-1])+1,len(v)]
 dur=np.diff(left)
 return int((8**4)*v[-1]+(8**3)*min(7,dur[-1])+(8**2)*min(7,dur[-2] if len(dur)>=2 else 0)+8*min(7,dur[-3] if len(dur)>=3 else 0)+int(np.sum(v[-5:]!=v[-6:-1])))
def encode(v,arm):
 keys=np.array([key(q,arm) for q in v]);counts=Counter(keys[A[I]])
 cs=sorted(counts,key=lambda k:(-counts[k],k))[:511]
 tab={k:i for i,k in enumerate(cs)}
 j=np.array([tab.get(k,511) for k in keys])
 return csr_matrix((np.ones(len(I)),(I,j)),shape=(len(t),512)),len(cs),float(np.mean(j[S[I]]!=511))
out['lex']={};decisions={};arms={}
out['native_regime_train']=int(sum(C&A[I]));out['native_regime_monitor']=int(sum(C&S[I]));out['lagged_regime_monitor']=int(sum(L&S[I]))
out['regime_dates']=int(np.unique(O[I][C&S[I]]//86400).size)
out['different_clocks']=int(sum(S[I]&(C!=L)))
for name,v in [('raw_events',F),('smooth_events',Z),('conditional',np.where(C[:,None],Z,F)),('lagged',np.where(L[:,None],Z,F))]:
 x,cap,cov=encode(v,'events');out['lex'][name]=[cap,cov];arms[name]=x
 out[name+'_modified_rate']=float(np.mean(v[S[I]]!=F[S[I]]))
x=np.zeros((len(t),1));x[I,0]=C.astype(float)
arms['regime_only']=x
for name,x in arms.items():
 X=x[A];P=lp[A];Y=y[A]
 def loss(beta):
   l=P+X@beta
   return float(np.mean(np.logaddexp(0,l)-Y*l)+.01*(beta@beta)),X.T@(expit(l)-Y)/len(Y)+.02*beta
 fit=minimize(loss,np.zeros(X.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-6
 pp=p.copy();pp[S]=expit(lp[S]+x[S]@fit.x)
 assert np.array_equal(pp[~S],p[~S])
 out['arms'][name]=measure(pp>prior,pp)
 decisions[name]=pp>prior
out['different_conditional_events']=int(sum(B&(decisions['conditional']!=decisions['raw_events'])))
print(json.dumps(out))
