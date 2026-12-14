import sys,json,hashlib,zipfile,io,csv
from pathlib import Path
import numpy as np
pins={}
def read(roots,slug,expected,extra=None):
 out={};files=sorted(f for root in roots for f in Path(root).glob(f'{slug}-1h-202[01]-??.zip'))
 if extra:files.append(Path(extra))
 assert len(files)==expected
 for f in files:
  h,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n==f.name and hashlib.sha256(f.read_bytes()).hexdigest()==h and n not in pins
  pins[n]=h
  with zipfile.ZipFile(f) as z:
   for row in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))):
    if row[0]=='open_time':continue
    k,cl=int(row[0]),int(row[6]); assert 1577836800000<=k<1640995200000 and cl<1640995200000 and k%3600000==0
    if cl-k!=3599999:continue
    assert k//1000 not in out
    out[k//1000]=float(np.log(float(row[4])/float(row[1])))
 return out
btc=read(sys.argv[2:3],'BTCUSDT',24);eth=read(sys.argv[3:5],'ETHUSDT',24,sys.argv[6]);gold=read(sys.argv[5:6],'PAXGUSDT',16)

from scipy.special import expit,logit
from scipy.optimize import minimize
out={}
for H,archive,sha,key in [(3600,'exotic54','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546','cut'),(86400,'daily39','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383','additive')]:
 f=Path(sys.argv[1])/archive/'private_predictions.npz';assert hashlib.sha256(f.read_bytes()).hexdigest()==sha
 z=np.load(f);t=z['t'];assert (t<1640995200).all() and (t%H==0).all() and (np.diff(t)>0).all()
 O=t-H;y=z['y'].astype(bool);p=z[key];prior=z['prior'];cut=p>prior
 X=np.zeros((len(t),3));ice=np.zeros(len(t),bool)
 for j,o in enumerate(O):
  ks=range(int(o)-H-3600,int(o)-3600,3600)
  assert len(ks)*3600==H
  if any(k not in d for d in (btc,eth,gold) for k in ks):continue
  X[j]=[sum(d[k] for k in ks) for d in (btc,eth,gold)];ice[j]=True
 C=1609459200;A=(t<C)&ice;B=(O>=C);S=B&ice
 M=O.astype('datetime64[s]').astype('datetime64[M]')
 w=cut!=y;off=logit(np.clip(p,1e-10,1-1e-10))
 def ba(g):return float(np.mean([(g[B&(y==c)]==c).mean() for c in (0,1)]))
 def stat(q,pp):
  d=q!=cut;rp=d&w;ha=d&~w
  m=np.array([[sum(j&rp&(y==c))-sum(j&ha&(y==c)) for c in (0,1)]+[sum(j&(y==c)) for c in (0,1)] for k in np.unique(M[B]) for j in [B&(M==k)]])
  b=m[np.random.default_rng(42).integers(0,len(m),(4096,len(m)))].sum(1)
  return dict(ba=ba(q),brier=float(np.square(pp[B]-y[B]).mean()),repairs=int(sum(B&rp)),harms=int(sum(B&ha)),p05_pp=float(np.quantile(50*(b[:,:2]/b[:,2:]).sum(1),.05)))
 out[str(H)]=Q=dict(train=int(sum(A)),matched=int(sum(S)),monitor=int(sum(B)),base=stat(cut,p),arms={})
 relative=X[:,:2]-X[:,2,None]
 rec=np.c_[relative+X[:,2,None],X[:,2]]
 assert np.allclose(rec,X,atol=1e-10)
 ppall={}
 for name,x in [('crypto',X[:,:2]),('paxg_only',X[:,2:]),('direct',X),('relative',relative),('relative_plus_paxg',np.c_[relative,X[:,2]]),('reconstructed',rec)]:
  x=x/x[A].std(0);C0=x[A];P0=off[A];Y=y[A]
  def loss(beta):
   l=P0+C0@beta
   return float(np.mean(np.logaddexp(0,l)-Y*l)+.01*beta@beta),C0.T@(expit(l)-Y)/len(Y)+.02*beta
  fit=minimize(loss,np.zeros(C0.shape[1]),method='BFGS',jac=True,tol=1e-8)
  assert fit.success or np.linalg.norm(fit.jac)<1e-6
  pp=p.copy();pp[S]=expit(off[S]+x[S]@fit.x);ppall[name]=pp
  Q['arms'][name]=stat(pp>prior,pp)
 assert np.allclose(ppall['direct'],ppall['reconstructed'],atol=1e-8,rtol=0) and np.array_equal(ppall['direct']>prior,ppall['reconstructed']>prior)
 Q['new_basis_decisions']=int(sum((ppall['direct']>prior)!=(ppall['relative_plus_paxg']>prior)))
out['pins']=pins
print(json.dumps(out))

