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
btc=read(sys.argv[1:2],'BTCUSDT',24);eth=read(sys.argv[2:4],'ETHUSDT',24,sys.argv[4])

from scipy.special import expit,logit
from scipy.optimize import minimize
S={};prev=None;level=np.zeros(2);age=np.zeros(2);peak=np.ones(2);run=0
for t in sorted(btc.keys()&eth.keys()):
 if prev is None or t-prev!=3600 or t==1609459200:
  level[:]=0;age[:]=0;peak[:]=1;run=0
 stage=np.sign([btc[t],eth[t]])
 opening=(level==0)&(stage!=0)
 age+=(level!=0);age[opening]=0
 level+=stage;peak=np.maximum(peak,abs(level));peak[(level==0)|opening]=1;age[level==0]=0
 sign=np.sign(level);a=np.log1p(age);r=np.where(level!=0,1.0-abs(level)/peak,0.0)
 disagree=float(sign[0]*sign[1]<0)
 inner_sign=sign[np.argmin(age)] if age[0]!=age[1] and np.all(level!=0) else 0
 d_age=abs(a[0]-a[1])
 S[t]=(run,np.r_[sign,a,r],np.array([disagree*float(r.mean()),inner_sign*disagree*d_age]),stage)
 run+=1;prev=t
f=Path(sys.argv[5]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (np.diff(t)>0).all()
O=t-86400;y=z['y'].astype(bool);p=z['additive'];prior=z['prior'];b=p>prior
X=[];C=[];Q=[];D=[];Last=[];I=[]
for j,o in enumerate(O):
 v=int(o)-7200
 if v not in S or S[v][0]<48:continue
 prev=S[v-86400]
 assert all(k in S for k in range(v-23*3600,v+3600,3600))
 s=np.array([S[k][-1] for k in range(v-23*3600,v+3600,3600)])
 I.append(j);X.append(np.r_[s[-6:].mean(0),abs(s[-6:]).mean(0),s.mean(0),abs(s).mean(0)])
 win=range(v-23*3600,v+3600,3600)
 C.append(np.mean([S[k][1] for k in win],axis=0));Q.append(np.mean([S[k][2] for k in win],axis=0))
 D.append(np.mean([[S[k][2][0],S[k-86400][2][1]] for k in win],axis=0))
 Last.append(np.r_[S[v][1],S[v][2]])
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
for name,Z in [('rolling',X),('separate',C),('joint',np.c_[C,Q]),('lag24',np.c_[C,D]),('last',Last)]:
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


