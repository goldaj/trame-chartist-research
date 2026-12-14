import sys,json,hashlib,zipfile,io,csv
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import minimize
pins={};R={}
for f in sorted(Path(sys.argv[1]).glob('USDCUSDT-1h-202[01]-??.zip')):
 h,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n==f.name and hashlib.sha256(f.read_bytes()).hexdigest()==h
 pins[n]=h
 with zipfile.ZipFile(f) as z:
  for row in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))):
   if row[0]=='open_time':continue
   k,cl=int(row[0]),int(row[6]); assert 1577836800000<=k<1640995200000 and cl<1640995200000 and k%3600000==0
   if cl-k!=3599999:continue
   hi,lo,c,b,bb=[float(row[j]) for j in (2,3,4,5,9)]
   if b<=0:continue
   assert 0<=bb<=b and k//1000 not in R
   d=2*bb/b-1
   R[k//1000]=[int(abs(c-1)<.00010000001),int(max(abs(hi-1),abs(lo-1))<.00010000001),int(np.sign(d)) if abs(d)>=.4 else 0]
assert len(pins)==24
f=Path(sys.argv[2]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (t%86400==0).all() and (np.diff(t)>0).all()
O=t-86400;y=z['y'].astype(bool);p=z['additive'];prior=z['prior'];base=p>prior
def metrics(q):
 k=0;m=0;last=0
 for s in q:
  k=k+1 if s and s==last else int(s!=0);last=s;m=max(m,k)
 return [q.sum()/24,(q!=0).mean(),m/24]
def spectrum(o):
 keys=range(o-25*3600,o-3600,3600)
 if any(k not in R for k in keys):return None
 a=np.array([R[k] for k in keys])
 contained=a[:,1].astype(bool)
 n=int(sum(contained));mask=np.zeros(24,bool);mask[np.random.default_rng(o//86400+88117).choice(24,n,replace=False)]=True
 return np.r_[a[:,0].mean(),n/24,metrics(a[:,2]),metrics(np.where(contained,a[:,2],0)),metrics(np.where(mask,a[:,2],0))]
X=np.zeros((len(O),14));E=np.zeros(len(O),bool)
for j,o in enumerate(O):
 v=spectrum(int(o));u=spectrum(int(o)-86400)
 if v is not None and u is not None:E[j]=True;X[j]=np.r_[v,u[5:8]]
C=1609459200;A=(t<C)&E;B=(O>=C);S=B&E
def ba(g):return float(np.mean([(g[B&(y==c)]==c).mean() for c in (0,1)]))

M=O.astype('datetime64[s]').astype('datetime64[M]')
out=dict(train=int(sum(A)),matched=int(sum(S)),monitor=int(sum(B)),base=ba(base),brier=float(np.square(p[B]-y[B]).mean()),pins=pins,arms={})
F=X;lp=logit(np.clip(p,1e-10,1-1e-10))
out['contained_flow_days']=int(sum(S&(F[:,6]>0)))
out['contained_flow_three_plus_days']=int(sum(S&(F[:,7]*24>=3)))
for name,x in [('price',F[:,:2]),('raw',F[:,:5]),('inside',np.c_[F[:,:2],F[:,5:8]]),('same_hours',np.c_[F[:,:2],F[:,8:11]]),('lagged',np.c_[F[:,:2],F[:,11:14]])]:
 sd=x[A].std(0);x=x/np.where(sd>0,sd,1)
 X=x[A];P0=lp[A];Y=y[A]
 def loss(beta):
  l=P0+X@beta
  return float(np.mean(np.logaddexp(0,l)-Y*l)+.01*beta@beta),X.T@(expit(l)-Y)/len(Y)+.02*beta
 fit=minimize(loss,np.zeros(X.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-6
 pp=p.copy();pp[S]=expit(lp[S]+x[S]@fit.x);q=pp>prior
 d=q!=base;rp=B&d&(q==y);ha=B&d&(base==y)
 rows=np.array([[sum(m&rp&(y==v))-sum(m&ha&(y==v)) for v in (0,1)]+[sum(m&(y==v)) for v in (0,1)] for k in np.unique(M[B]) for m in [B&(M==k)]])
 boot=rows[np.random.default_rng(42).integers(0,len(rows),(4096,len(rows)))].sum(1)
 out['arms'][name]=dict(ba=ba(q),brier=float(np.square(pp[B]-y[B]).mean()),repairs=int(rp.sum()),harms=int(ha.sum()),p05_pp=float(np.quantile(50*(boot[:,:2]/boot[:,2:]).sum(1),.05)))
print(json.dumps(out))

