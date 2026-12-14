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
f=Path(sys.argv[1]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (t%3600==0).all() and (np.diff(t)>0).all()
O=t-3600;y=z['y'].astype(bool);p=z['cut'];prior=z['prior'];cut=p>prior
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
def pars(x):
 m=[]
 for c in (0,1):
  q=x[A&(y[I]==c)];o=[np.bincount(q[:,:,j].ravel(),minlength=3)+1. for j in range(3)]
  z=[k/k.sum() for k in o];i=np.bincount((3*q[:,:,0]+q[:,:,1]).ravel(),minlength=9)+1.
  j=np.bincount((9*q[:,:,0]+3*q[:,:,1]+q[:,:,2]).ravel(),minlength=27)+1.
  m.append([np.einsum('i,j,k->ijk',*z).ravel(),(i[:,None]/i.sum()*z[2][None,:]).ravel(),j/j.sum()])
 return np.array(m)
for name,Z,index in [('factor',X,0),('btc_eth_block',X,1),('joint',X,2),('peg_shuffled',YP,2),('shrunk',X,-1),('last_joint',X[:,-1:,:],2),('neutral_only',X,3)]:
 table=pars(Z);T=table[:,index] if 0<=index<=2 else (table[:,2]+table[:,0])/2
 codes=9*Z[:,:,0]+3*Z[:,:,1]+Z[:,:,2]
 raw=(np.log(T[1][codes])-np.log(T[0][codes])).sum(1)/Z.shape[1]
 if index==3:
  raw=(Z[:,:,2]==1).mean(1);raw=raw-raw[A].mean()
 raw=raw/raw[A].std()
 C0=raw[A,None]; P0=off[I[A]];Y=y[I[A]]
 def loss(beta):
  l=P0+C0@beta
  return float(np.mean(np.logaddexp(0,l)-Y*l)+.01*beta@beta),C0.T@(expit(l)-Y)/len(Y)+.02*beta
 fit=minimize(loss,np.zeros(1),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-6
 prob=p.copy();prob[I[S]]=expit(off[I[S]]+raw[S]*fit.x[0]);Q=prob>prior
 out['arms'][name]=measure(Q,prob);pred[name]=Q
out['joint_changes_vs_factor']=int(sum(B&(pred['joint']!=pred['factor'])))
print(json.dumps(out))

