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
f=Path(sys.argv[1]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (t%86400==0).all() and (np.diff(t)>0).all()
O=t-86400;y=z['y'].astype(bool);p=z['additive'];prior=z['prior'];cut=p>prior
X=[];YP=[];I=[]
for j,o in enumerate(O):
 k=range(int(o)-25*3600,int(o)-3600,3600)
 if any(t not in q for q in (btc,eth,gold) for t in k):continue
 x=np.sign([[btc[t],eth[t],gold[t]] for t in k]).astype(int)+1;X.append(x);I.append(j)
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

from sklearn.metrics import roc_auc_score
Q=pars(X);codes=9*X[:,:,0]+3*X[:,:,1]+X[:,:,2]
d0=np.stack([np.bincount(codes[A&(y[I]==c)].ravel(),minlength=27) for c in (0,1)])
d1=np.stack([np.bincount(codes[S&(y[I]==c)].ravel(),minlength=27) for c in (0,1)])
support=np.min(np.r_[d0,d1],axis=0)>=20
logratio=lambda z:np.log((z[1]+1)/(z[1]+1).sum())-np.log((z[0]+1)/(z[0]+1).sum())
r0,r1=map(logratio,(d0,d1))
cross=(r0*r1<0)
train=d0.sum(0);test=d1.sum(0)
out['drift']=dict(tested_cases=int(sum(support)),reversed_cases=int(sum(support&cross)),reversed_hour_fraction=float(test[support&cross].sum()/test.sum()),unsupported_hour_fraction=float(test[~support].sum()/test.sum()),tv=.5*float(np.abs(test/test.sum()-train/train.sum()).sum()),supported_rho=float(np.corrcoef(r0[support],r1[support])[0,1]))
for name,index in [('factors',0),('btc_eth_block',1),('joint',2)]:
 tab=Q[:,index]
 f=(np.log(tab[1,codes])-np.log(tab[0,codes])).sum(1)
 bins=np.digitize(f,np.quantile(f[A],[.25,.5,.75]));u={}
 for label,q in [('train',A),('monitor',S)]:
  t=y[I][q]
  u[label]=dict(auc=float(roc_auc_score(t,f[q])),total=int(sum(q)),quartiles=[dict(n=int(sum(q&(bins==j))),up_rate=float(y[I][q&(bins==j)].mean()) if (q&(bins==j)).any() else None) for j in range(4)])
 out['arms'][name]=u
print(json.dumps(out))
