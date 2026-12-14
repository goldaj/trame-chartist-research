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
    out[k//1000]=np.log([float(row[1]),float(row[4])])
 return out
btc=read(sys.argv[1:2],'BTCUSDT',24);eth=read(sys.argv[2:4],'ETHUSDT',24,sys.argv[5]);peg=read(sys.argv[4:5],'ETHBTC',24)


from scipy.special import expit,logit
from scipy.optimize import minimize
f=Path(sys.argv[6]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (np.diff(t)>0).all()
O=t-3600;y=z['y'].astype(bool);p=z['cut'];prior=z['prior'];b=p>prior


X=[];C=[];Q=[];D=[];I=[]
S={k:float(np.diff(peg[k]-eth[k]+btc[k])[0])*10000 for k in (btc.keys()&eth.keys()&peg.keys())}
def seq(a):
 f=(a[1:]*a[:-1]<0)&(abs(a[1:])>1e-10)&(abs(a[:-1])>1e-10)
 return [f.mean(),np.mean(f*np.minimum(abs(a[1:]),abs(a[:-1])))]
for j,o in enumerate(O):
 v=int(o)-7200
 if any(k not in S for k in range(v-47*3600,v+3600,3600)):continue
 A=np.array([S[k] for k in range(v-47*3600,v+3600,3600)]);a=A[-24:]
 X.append([a.mean(),abs(a).mean(),np.quantile(abs(a),.95)])
 C.append(seq(a));Q.append(seq(np.random.default_rng(v//3600+831).permutation(a)))
 D.append(seq(A[:24]));I.append(j)
I=np.array(I);tr=t[I]<1609459200;mo=O[I]>=1609459200;mons=O>=1609459200
assert tr.sum()+mo.sum()<=len(I)
off=logit(np.clip(p,1e-10,1-1e-10));month=O.astype('datetime64[s]').astype('datetime64[M]')
windows=np.unique(month[mons]);weight=np.array([np.sum(mons&(y==c)) for c in [0,1]])
def metrics(prob):
 q=prob>prior;d=b!=q;fix=d&(b!=y);breaks=d&(b==y)
 cb=np.array([np.sum(mons&(q==y)&(y==c)) for c in [0,1]])
 B=np.array([[np.sum(m&(y==c)&fix)-np.sum(m&(y==c)&breaks) for c in [0,1]]+[np.sum(m&(y==c)) for c in [0,1]] for k in windows for m in [mons&(month==k)]])
 a=B[np.random.default_rng(42).integers(0,len(B),(4096,len(B)))].sum(1)
 return dict(ba=float((cb/weight).mean()),brier=float(np.square(prob[mons]-y[mons]).mean()),repairs=int((mons&fix).sum()),harms=int((mons&breaks).sum()),min95=float(np.quantile(50*(a[:,:2]/a[:,2:]).sum(1),.05)))
out=dict(train=int(tr.sum()),monitor=int(mons.sum()),matched=int(mo.sum()),base=metrics(p),arms={},pins=pins)
for name,Z in [('distribution',X),('sequence',np.c_[X,C]),('shuffled',np.c_[X,Q]),('lag24',np.c_[X,D])]:
 Z=np.array(Z);u=Z[tr].mean(0);v=Z[tr].std(0);keep=np.ptp(Z[tr],axis=0)>0;assert keep.any();Z=(Z[:,keep]-u[keep])/v[keep]
 T=Z[tr];P=off[I[tr]];Y=y[I[tr]]
 def loss(c):
  l=P+T@c
  return float(np.mean(np.logaddexp(0,l)-Y*l)+.03*(c@c)),T.T@(expit(l)-Y)/len(Y)+.06*c
 fit=minimize(loss,np.zeros(Z.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-6
 prob=p.copy();prob[I[mo]]=expit(off[I[mo]]+Z[mo]@fit.x)
 out['arms'][name]=metrics(prob)|{'active_features':int(keep.sum()),'total_features':len(keep)}
print(json.dumps(out))



