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
 h=list(range(int(o)-25*3600,int(o)-3600,3600))
 assert len(h)==24 and h[-1]+3600==o-3600
 if any(k not in P for k in h):continue
 I.append(j);F.append([int(np.sign(P[k].sum()))+1 for k in h])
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

from zoneinfo import ZoneInfo
from datetime import timezone
h=O[I]-25*3600
utc=(h//3600)%2
nyz=ZoneInfo('America/New_York')
ny=np.array([datetime.fromtimestamp(int(x),timezone.utc).astimezone(nyz).hour%2 for x in h])
shifted=((h-86400)//3600)%2;assert np.array_equal(utc,shifted)
rng=np.random.default_rng(42);rand=rng.integers(0,2,len(I))
ix0=np.arange(0,24,2);ix1=np.arange(1,24,2)
def align(phase):return np.where(phase[:,None]==0,F,np.c_[F[:,ix1],F[:,ix0]][:,np.ravel(np.column_stack([np.arange(12),np.arange(12,24)]))])
assert np.array_equal(align(np.ones(len(I))),F[:,np.ravel(np.column_stack([ix1,ix0]))])
U=align(utc);UC=align(1-utc)
def feat(train_matrix,apply_matrix,blocks):
 x=np.zeros(len(t))
 for J in blocks:
   f=train_matrix[:,J]
   counts=[np.bincount(f[A[I]&(y[I]==c)].ravel(),minlength=3)+1 for c in (0,1)]
   zll=np.log(counts[1]/counts[1].sum())-np.log(counts[0]/counts[0].sum())
   x[I]+=zll[apply_matrix[:,J]].sum(1)/24
 return x[:,None]
for name,l,r,groups in [('iid',F,F,[np.arange(24)]),('window',F,F,[ix0,ix1]),('utc',U,U,[ix0,ix1]),('utc_cross',U,UC,[ix0,ix1]),('new_york',align(ny),align(ny),[ix0,ix1]),('random',align(rand),align(rand),[ix0,ix1])]:
 x0=feat(l,l,groups); s=x0[A].std(0); X=x0[A]/s;L=lp[A];Y=y[A]
 def loss(beta):
   l=L+X@beta
   return float(np.mean(np.logaddexp(0,l)-Y*l)+.01*(beta@beta)),X.T@(expit(l)-Y)/len(Y)+.02*beta
 fit=minimize(loss,np.zeros(X.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-6
 x=feat(l,r,groups)/s
 pp=p.copy();pp[S]=expit(lp[S]+x[S]@fit.x)
 assert np.array_equal(pp[~S],p[~S])
 out['arms'][name]=measure(pp>prior,pp)|{'coef':fit.x.tolist()}
out['utc_nyc_phase_disagreement']=int(sum((utc!=ny)&S[I]))
print(json.dumps(out))
