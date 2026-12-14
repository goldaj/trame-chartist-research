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

def js_parts(a,b):
 m=(a+b)/2
 def kl(x,z):
  i=x>0
  return float((x[i]*np.log2(x[i]/z[i])).sum())
 u=a.sum(0);v=b.sum(0);h=m.sum(0)
 j=(kl(a,m)+kl(b,m))/2
 j3=(kl(u,h)+kl(v,h))/2
 r=[]
 for i in range(3):
  r.append((0.5*u[i]*kl(a[:,i]/u[i],m[:,i]/h[i]) if u[i] else 0)+(0.5*v[i]*kl(b[:,i]/v[i],m[:,i]/h[i]) if v[i] else 0))
 assert abs(j-j3-sum(r))<1e-12
 return [j,j3,r]
def count(q):
 a=(3*q[:,:,0]+q[:,:,1])*3+q[:,:,2]
 v=np.bincount(a.ravel(),minlength=27).reshape(9,3)
 return dict(table=v.tolist(),dates=len(q),days_with_neutral=int((q[:,:,2]==1).any(1).sum()),neutral_per_day=np.quantile((q[:,:,2]==1).sum(1),[0,.5,1.]).tolist()),v/v.sum()
aw,ww=count(X[A]);am,wm=count(X[S]);print(json.dumps(dict(warm=aw,monitor=am,marginals=[ww.sum(0).tolist(),wm.sum(0).tolist()],js_bits=js_parts(ww,wm))))
