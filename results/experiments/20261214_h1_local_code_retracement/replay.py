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
def parse(path,period=0):
 mode=0;turn=0;total=0;lo=hi=0;span=0
 result=[]
 for x in path:
  span+=1;total+=x
  if mode==0:
   lo=min(lo,total);hi=max(hi,total)
   if total-lo>=2:mode=1;turn=total
   elif hi-total>=2:mode=-1;turn=total
  else:
   if mode*total>mode*turn:turn=total
  done=span==period if period else (mode*(turn-total)>=2 if mode else False)
  result.append([span,total/span,mode,float(done)])
  if done:mode=turn=total=lo=hi=span=0
 return np.array(result)
tape=[];sg=[];segments=[];last=None
for tm in sorted(btc.keys()&eth.keys()):
 if last is None or tm-last!=3600 or tm==1609459200:
  if tape:segments.append((tape,sg))
  tape=[];sg=[]
 a=int(np.sign(btc[tm]));b=int(np.sign(eth[tm]))
 x=0 if not a*b else {(+1,+1):-2,(-1,-1):-1,(+1,-1):2,(-1,+1):1}[a,b]
 tape.append(tm);sg.append(x);last=tm
if tape:segments.append((tape,sg))
warm=[];analysis=[]
for t,path in segments:
 r=parse(path)
 state=parse([-x for x in path])
 assert np.array_equal(r[:,[0,3]],state[:,[0,3]]) and np.array_equal(r[:,[1,2]],-state[:,[1,2]])
 if t[0]<1609459200:warm.extend(r[r[:,3]>0,0].tolist())
 analysis.append(r)
N=max(2,int(round(np.mean(warm))));S={}
for (t,path),r in zip(segments,analysis):
 f=parse(path,N)
 for i,(k,x,j,z) in enumerate(zip(t,path,r,f)):
  j=np.copy(j);z=np.copy(z);j[0]=np.log1p(j[0]);z[0]=np.log1p(z[0])
  S[k]=(i,x,j,z)
f=Path(sys.argv[5]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (np.diff(t)>0).all()
O=t-3600;y=z['y'].astype(bool);p=z['cut'];prior=z['prior'];b=p>prior
X=[];C=[];D=[];I=[]
for j,o in enumerate(O):
 v=int(o)-7200
 if v not in S or S[v][0]<23:continue
 s=np.array([S[k][1] for k in range(v-23*3600,v+3600,3600)])
 I.append(j);X.append(np.r_[s[-6:].mean(),s[-6:].std(),(s[-6:]==0).mean(),s.mean(),s.std(),(s==0).mean()])
 C.append(S[v][2]);D.append(S[v][3])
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
for name,Z in [('rolling',X),('dynamic',np.c_[X,C]),('fixed24',np.c_[X,D])]:
 Z=np.array(Z);u=Z[tr].mean(0);v=Z[tr].std(0);keep=np.ptp(Z[tr],axis=0)>0;assert keep.any();Z=(Z[:,keep]-u[keep])/v[keep]
 T=Z[tr];P=off[I[tr]];Y=y[I[tr]]
 def loss(c):
  l=P+T@c
  return float(np.mean(np.logaddexp(0,l)-Y*l)+.03*(c@c)),T.T@(expit(l)-Y)/len(Y)+.06*c
 fit=minimize(loss,np.zeros(Z.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-6
 prob=p.copy();prob[I[mo]]=expit(off[I[mo]]+Z[mo]@fit.x)
 out['arms'][name]=metrics(prob)|{'active_features':int(keep.sum()),'total_features':len(keep)}
out['dynamic_cuts']={'train':int(np.sum(np.array(C)[tr,-1])),'monitor':int(np.sum(np.array(C)[mo,-1]))}
out['fixed_cuts']={'train':int(np.sum(np.array(D)[tr,-1])),'monitor':int(np.sum(np.array(D)[mo,-1]))}
out['fixed_period']=N
out['duration_train_closed_mean']=float(np.mean(warm))
print(json.dumps(out))


