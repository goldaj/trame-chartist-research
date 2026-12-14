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
from collections import Counter
import datetime
btc=read(sys.argv[1:2],'BTCUSDT',24)

from scipy.special import expit,logit
from scipy.optimize import minimize
f=Path(sys.argv[2]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (np.diff(t)>0).all()
O=t-3600;y=z['y'].astype(bool);p=z['cut'];prior=z['prior'];b=p>prior

X=[];C=[];D=[];E=[];I=[];same=0
def analogous(s,which):
 key=tuple(s[-3:])
 if which==1:key=tuple(sorted(key))
 if which==2:key=key[::-1]
 for k in range(len(s)-8,-1,-1):
  cand=tuple(s[k:k+3]);cand=tuple(sorted(cand)) if which==1 else cand
  if key!=cand:continue
  assert k+5<=len(s)-3
  return [s[k+3],s[k+4],np.log1p(len(s)-3-k)]
 return None
for j,o in enumerate(O):
 v=int(o)-7200
 if any(k not in btc for k in range(v-47*3600,v+3600,3600)):continue
 s=np.array([np.sign(btc[k]) for k in range(v-47*3600,v+3600,3600)])
 a,c,d=[analogous(s,i) for i in [0,1,2]]
 if a is None or c is None or d is None:continue
 I.append(j);X.append(np.r_[s[-6:].mean(),(s[-6:]==0).mean(),s[-24:].mean(),(s[-24:]==0).mean()])
 C.append(a);D.append(c);E.append(d)
 same+=int(a==c and O[j]>=1609459200)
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
for name,Z in [('rolling',X),('ordered',np.c_[X,C]),('unordered',np.c_[X,D]),('reverse',np.c_[X,E])]:
 Z=np.array(Z);u=Z[tr].mean(0);v=Z[tr].std(0);keep=np.ptp(Z[tr],axis=0)>0;assert keep.any();Z=(Z[:,keep]-u[keep])/v[keep]
 T=Z[tr];P=off[I[tr]];Y=y[I[tr]]
 def loss(c):
  l=P+T@c
  return float(np.mean(np.logaddexp(0,l)-Y*l)+.03*(c@c)),T.T@(expit(l)-Y)/len(Y)+.06*c
 fit=minimize(loss,np.zeros(Z.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-6
 prob=p.copy();prob[I[mo]]=expit(off[I[mo]]+Z[mo]@fit.x)
 out['arms'][name]=metrics(prob)|{'active_features':int(keep.sum()),'total_features':len(keep)}
out['ordered_matches_same_features_as_unordered']=same
print(json.dumps(out))
