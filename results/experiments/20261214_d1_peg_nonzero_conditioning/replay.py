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
btc=read(sys.argv[2:3],'BTCUSDT',24);eth=read(sys.argv[3:5],'ETHUSDT',24,sys.argv[6]);peg=read(sys.argv[5:6],'USDCUSDT',24)

from scipy.special import expit,logit
from scipy.optimize import minimize
f=Path(sys.argv[1]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (t%86400==0).all() and (np.diff(t)>0).all()
O=t-86400;y=z['y'].astype(bool);p=z['additive'];prior=z['prior'];cut=p>prior
X=[];YP=[];I=[]
for j,o in enumerate(O):
 k=range(int(o)-25*3600,int(o)-3600,3600)
 if any(t not in q for q in (btc,eth,peg) for t in k):continue
 x=np.sign([[btc[t],eth[t],peg[t]] for t in k]).astype(int)+1;X.append(x);I.append(j)
 f=x.copy();f[:,2]=f[np.random.default_rng(int(o)//86400+17255).permutation(24),2];YP.append(f)
I=np.asarray(I);X=np.asarray(X);YP=np.asarray(YP)
C=1609459200;A=t[I]<C;B=O>=C;S=O[I]>=C
M=O.astype('datetime64[s]').astype('datetime64[M]')
w=cut!=y;off=logit(np.clip(p,1e-10,1-1e-10))
def ba(g):return float(np.mean([(g[B&(y==c)]==c).mean() for c in (0,1)]))
def measure(v,prob):
 d=v!=cut;rp=d&w;ha=d&~w
 m=np.array([[sum(j&rp&(y==c))-sum(j&ha&(y==c)) for c in (0,1)]+[sum(j&(y==c)) for c in (0,1)] for k in np.unique(M[B]) for j in [B&(M==k)]])
 b=m[np.random.default_rng(42).integers(0,len(m),(4096,len(m)))].sum(1)
 return dict(ba=ba(v),brier=float(np.square(prob[B]-y[B]).mean()),repairs=int(sum(B&rp)),harms=int(sum(B&ha)),p05_pp=float(np.quantile(50*(b[:,:2]/b[:,2:]).sum(1),.05)))
out=dict(train=int(sum(A)),matched=int(sum(S)),monitor=int(sum(B)),base=measure(cut,p),pins=pins,arms={});pred={}

ZP=X.copy()
for j,orig in enumerate(O[I]):
 k=np.flatnonzero(X[j,:,2]!=1)
 ZP[j,k,2]=X[j,np.random.default_rng(int(orig)//86400+17255).permutation(k),2]
assert np.array_equal(ZP[:,:,2]==1,X[:,:,2]==1)
def evidence(Z,cond):
 K=9*Z[:,:,0]+3*Z[:,:,1]+Z[:,:,2]
 chosen=Z[:,:,2]!=1 if cond else np.ones(K.shape,bool)
 ll=[]
 for c in [0,1]:
  mask=A&(y[I]==c)
  count=(1+np.bincount(K[mask][chosen[mask]],minlength=27)).reshape(9,3).astype(float)
  if cond:count[:,1]=0
  dist=count/count.sum()
  if cond:
   fac=dist.sum(0)[None,:]*dist.sum(1)[:,None]
   odds=np.divide(dist,fac,where=fac>0,out=np.ones_like(dist))
   ll.append(np.log(odds.ravel()))
  else:ll.append(np.log(dist.ravel()))
 return ((ll[1]-ll[0])[K]*chosen).sum(1),chosen.sum(1)
out['active_by_period']=[np.quantile(np.sum(X[mask,:,2]!=1,axis=1),[0,.5,1.]).tolist() for mask in [A,S]]
for name,Z,cond,divide in [('joint',X,False,False),('neutral_only',X,False,False),('nonzero_by_24',X,True,False),('nonzero_by_active',X,True,True),('nonzero_shuffled',ZP,True,True)]:
 raw,n=evidence(Z,cond)
 if name=='neutral_only':
  raw=(Z[:,:,2]==1).mean(1);raw-=raw[A].mean()
 else:
  raw=raw/np.maximum(n,1) if divide else raw/24
 raw=raw/raw[A].std()
 C0=raw[A,None]; P0=off[I[A]];Y=y[I[A]]
 def loss(beta):
  l=P0+C0@beta
  return float(np.mean(np.logaddexp(0,l)-Y*l)+.01*beta@beta),C0.T@(expit(l)-Y)/len(Y)+.02*beta
 fit=minimize(loss,np.zeros(1),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-6
 prob=p.copy();prob[I[S]]=expit(off[I[S]]+raw[S]*fit.x[0]);Q=prob>prior
 out['arms'][name]=measure(Q,prob);pred[name]=Q
out['switched_vs_shuffled']=int(sum(B&(pred['nonzero_by_active']!=pred['nonzero_shuffled'])))
print(json.dumps(out))
