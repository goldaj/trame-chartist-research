import numpy as np,sys,json,hashlib
from pathlib import Path
from scipy.special import expit,logit
from scipy.optimize import minimize
f=Path(sys.argv[1]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (t%3600==0).all() and (np.diff(t)>0).all()
O=t-3600;y=z['y'].astype(bool);p=z['cut'];prior=z['prior'];base=p>prior
import csv,zipfile,io

def load(dirs,asset,extra=None):
 files=sorted(f for root in dirs for f in Path(root).glob(f'{asset}-1h-202[01]-??.zip'))
 if extra:files.append(Path(extra))
 assert len(files)==24 and len({f.name for f in files})==24
 P={};pins={}
 for f in files:
  h,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n==f.name and hashlib.sha256(f.read_bytes()).hexdigest()==h
  pins[n]=h
  with zipfile.ZipFile(f) as zf:
   for row in csv.reader(io.TextIOWrapper(zf.open(zf.namelist()[0]))):
    if row[0]=='open_time':continue
    k,cl=int(row[0]),int(row[6]); assert 1577836800000<=k<1640995200000 and cl<1640995200000 and k%3600000==0
    if cl-k!=3599999:continue
    hi,lo,c,b,bb=[float(row[j]) for j in (2,3,4,5,9)]
    if b<=0:continue
    assert 0<=bb<=b and k//1000 not in P
    P[k//1000]=[np.log(c),np.log(hi/lo),int(max(abs(hi-1),abs(lo-1))<.00010000001),2*bb/b-1,b]
 return P,pins
U,Pu=load([sys.argv[2]],'USDCUSDT');V,Pv=load([sys.argv[3]],'BTCUSDT');W,Pw=load(sys.argv[4:6],'ETHUSDT',sys.argv[6])
pins=Pu|Pv|Pw
def feats(k):
 i=range(k-24*3600,k+3600,3600)
 if any(t not in q for q in (U,V,W) for t in i):return None
 a,b,c=[sum(q[t][4]<q[k][4] for t in range(k-24*3600,k,3600))/24 for q in (U,V,W)]
 return (b+c)/2,a-(b+c)/2
ok=np.zeros(len(O),bool);F=np.zeros((len(O),7))
for j,o in enumerate(O):
 k=int(o)-7200
 if k not in U:continue
 now,old=feats(k),feats(k-86400)
 if now is None or old is None:continue
 assert k+3600<=o-3600
 F[j]=np.r_[U[k][:4],now,old[1]];ok[j]=True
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
out['pins']=pins
out['inside_hours']=int(sum(S&(F[:,2]==1)))
decisions={}
A0=F[:,:3]; quiet=F[:,3]*F[:,2]; common=F[:,4]; differential=F[:,5]; old=F[:,6]
for name,x in [('price',A0),('common',np.c_[A0,common,differential]),('quiet',np.c_[A0,common,differential,quiet]),('interaction',np.c_[A0,common,differential,quiet,quiet*differential]),('lag_interaction',np.c_[A0,common,differential,quiet,quiet*old])]:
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
out['different_interaction']=int(sum(B&(decisions['quiet']!=decisions['interaction'])))
print(json.dumps(out))
