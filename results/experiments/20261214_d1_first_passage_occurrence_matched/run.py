import numpy as np,sys,json,hashlib
from pathlib import Path
from scipy.special import expit,logit
from scipy.optimize import minimize
f=Path(sys.argv[1]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (t%86400==0).all() and (np.diff(t)>0).all()
O=t-86400;y=z['y'].astype(bool);p=z['additive'];prior=z['prior'];base=p>prior
import csv,gzip,math
from datetime import datetime
root=Path(sys.argv[2]); G={}
for year,hs in {2017:'4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e',2018:'5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822',2019:'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c',2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}.items():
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
   P[hr]=np.log(qprice[-1]/qprice[0])
F=[];I=[]
for j,o in enumerate(O):
 stop=int(o)-3600
 mins=list(range(stop-48*3600,stop,3600));assert len(mins)==48 and mins[-1]+3600==stop
 if any(k not in P for k in mins):continue
 w=np.array([P[k] for k in mins]);scale=np.linalg.norm(w[:24])
 if not scale:continue
 I.append(j);F.append(w[24:]/scale)
F=np.asarray(F);I=np.asarray(I);ok=np.zeros(len(O),bool);ok[I]=True
K=1577836800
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
 return np.column_stack([k[:,-1],k.min(1),k.max(1),np.where(hit,np.sign(k[np.arange(len(k)),ix]),0),np.where(hit,(1+ix)/24,0)])
real=np.zeros((len(O),5));rev=real.copy();cycle=real.copy()
real[I]=fit_features(F);rev[I]=fit_features(F[:,::-1]);cycle[I]=fit_features(np.roll(F,12,axis=1))
valid=(real[:,3]!=0)&(rev[:,3]!=0)&(cycle[:,3]!=0)
S=S&valid;A=A&valid
out.update(train=int(sum(A)),matched=int(sum(S)),concordant=int(sum(S&(real[:,3]==rev[:,3]))),opposed=int(sum(S&(real[:,3]!=rev[:,3]))))
out['real_cross']=int(sum(S&(real[:,3]!=0)))
out['reverse_cross']=int(sum(S&(rev[:,3]!=0)))
out['different_sign']=int(sum(S&(real[:,3]!=rev[:,3])))
out['different_ranks']=int(sum(S&(real[:,4]!=rev[:,4])))
decisions={}
for name,x in [('net',real[:,:1]),('summary',real[:,:3]),('first',real),('reverse_rank',np.c_[real[:,:3],rev[:,3:]]),('rotation_rank',np.c_[real[:,:3],cycle[:,3:]])]:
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
 for key,mm in [('match',S),('concordant',S&(real[:,3]==rev[:,3])),('opposed',S&(real[:,3]!=rev[:,3]))]:
  d=(pp>prior)!=base
  out['arms'][name][key]=[int(sum(mm&d&(base!=y))),int(sum(mm&d&(base==y)))]
 decisions[name]=pp>prior
revq=decisions["reverse_rank"];newq=decisions["first"]
mon=O.astype("datetime64[s]").astype("datetime64[M]")
rows=np.array([[sum(m&(newq==v)&(y==v))-sum(m&(revq==v)&(y==v)) for v in (0,1)]+[sum(m&(y==v)) for v in (0,1)] for k in np.unique(mon[B]) for m in [B&(mon==k)]])
x=rows[np.random.default_rng(42).integers(0,len(rows),(4096,len(rows)))].sum(1)
out["first_minus_reverse"]={"different":int(sum(B&(newq!=revq))),"p05_p95_pp":np.quantile(50*(x[:,:2]/x[:,2:]).sum(1),[.05,.95]).tolist()}
print(json.dumps(out))
