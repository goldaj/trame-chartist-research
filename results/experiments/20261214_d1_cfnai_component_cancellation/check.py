import sys,json,hashlib
from pathlib import Path
from datetime import datetime
from collections import Counter
import openpyxl
files=list(map(Path,sys.argv[1:3]));pf=Path(sys.argv[3]);assert len(files)==2
PIN=["909f5ad8b96a0b2f6d2d0749299d3cd9935df7e4c6d4b5837cfe61a66cb48deb","6fcfff4b93ccf9699f0ce5180cf584e870d92596e764e60420a53aa007957afd"]
def parse(f,pin,mn,mx):
 assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
 w=openpyxl.load_workbook(f,read_only=True,data_only=True)
 E=list(w['release_dates'].iter_rows(min_row=mn,max_row=mx,max_col=3,values_only=True))
 assert all(d.year<2022 for d,m,a in E)
 R=w['cfnai_realtime'].iter_rows(max_col=len(E)*2+1,values_only=True)
 H=next(R)[1::2]
 assert H==tuple(f'CF{m.month}{m.year}' for d,m,a in E)
 rows={}
 for r in R:
  t=datetime.strptime(r[0],"%d-%b-%Y") if isinstance(r[0],str) else r[0]
  if t.year>=2022:break
  rows[(t.year,t.month)]=r[1::2]
 return w,E,rows
A,ea,ra=parse(files[0],PIN[0],18,101)
B,eb,rb=parse(files[1],PIN[1],19,53)
assert len(ea)==84 and len(eb)==35
assert next(B['release_dates'].iter_rows(min_row=18,max_row=18,max_col=3,values_only=True))==ea[-1]
all_e=ea+eb
mk=lambda m:(m.year,m.month)
ordinal=[12*m.year+m.month for d,m,a in all_e]
assert all(b-a==1 for a,b in zip(ordinal,ordinal[1:]))

def table(w,ed,name,prefix):
 r=w[name].iter_rows(max_col=len(ed)+1,values_only=True)
 h=next(r)
 assert h[1:]==tuple(f'{prefix}{m.month}{m.year}' for d,m,a in ed)
 out={}
 for row in r:
  d=datetime.strptime(row[0],"%d-%b-%Y") if isinstance(row[0],str) else row[0]
  if d.year>=2022:break
  out[mk(d)]=row[1:]
 return out
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import minimize
from datetime import timezone
data=[];p=None
for w,E,R in ((A,ea,ra),(B,eb,rb)):
 C=[table(w,E,n,s) for n,s in zip(('P&I','EU&H','C&H','SO&I'),('PI','EUH','CH','SOI'))]
 for j,(d,m,a) in enumerate(E):
  k=mk(m);v=R[k][j];comp=np.array([q[k][j] for q in C])
  if d.year>=2017 and p:
   kp,old,w0=p
   D=np.array([q[kp][j] for q in C])-old;rev=R[kp][j]-w0
   assert abs(v-sum(comp))<1e-10 and abs(rev-sum(D))<1e-10
   day=int(d.replace(tzinfo=timezone.utc).timestamp())//86400+2
   data.append((day,v,comp[1],v/sum(abs(comp)) if any(comp) else 0,1-abs(rev)/sum(abs(D)) if any(D) else 0))
  p=(k,comp,v)
arr=np.asarray(data); assert (np.diff(arr[:,0])>0).all()
assert hashlib.sha256(pf.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
z=np.load(pf);t=z['t'];assert (t<1640995200).all()
o=t//86400-1
i=np.searchsorted(arr[:,0],o,side='right')-1
assert np.all(arr[i[i>=0],0]<=o[i>=0])
age=o-arr[i,0]; ok=(i>=0)&(age<=45)
p=z['additive'];s=z['prior'];B=p>s;y=z['y'].astype(bool);l=logit(np.clip(p,1e-8,1-1e-8))
T=(t<1577836800)&ok
groupn=np.bincount(i[T],minlength=len(arr))
tw=1/groupn[i[T]];tw/=tw.sum()
def eval(q,p1,w):
 b=q!=B;f=w&b&(q==y);h=w&b&(q!=y)
 Z=np.array([[sum(j&f&(y==c))-sum(j&h&(y==c)) for c in (0,1)]+[sum(j&(y==c)) for c in (0,1)] for k in np.unique(i[w]) for j in [w&(i==k)]])
 R=Z[np.random.default_rng(42).integers(0,len(Z),(4096,len(Z)))].sum(1); R=R[(R[:,2:]>0).all(1)]
 return dict(n=int(w.sum()),covered=int(sum(w&ok)),episodes=len(Z),ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),brier=float(np.square(p1[w]-y[w]).mean()),repairs=int(f.sum()),harms=int(h.sum()),q05_delta_pp=float(np.quantile(50*(R[:,:2]/R[:,2:]).sum(1),.05)))
out={'train_episodes':int(sum(groupn>0))}
for name, raw in [('base',None),('level',arr[i,1]),('employment',arr[i,2]),('coherence',arr[i,3]),('cancellation',arr[i,4]),('age',age)]:
 pp=p.copy()
 if raw is not None:
  avg=np.dot(tw,raw[T]); sd=np.sqrt(np.dot(tw,np.square(raw[T]-avg)))
  X=(raw-avg)/sd
  def loss(c):
   u=l[T]+X[T]*c[0]
   return float(np.dot(tw,np.logaddexp(0,u)-u*y[T])+.03*c@c),np.array([np.dot(tw*X[T],expit(u)-y[T])+.06*c[0]])
  f=minimize(loss,[0],method='BFGS',jac=True,tol=1e-8);assert f.success or np.linalg.norm(f.jac)<1e-7
  pp[ok]=expit(l[ok]+X[ok]*f.x[0])
 q=pp>s;out[name]={}
 for yr,a,b in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
  w=(o>=a//86400)&(o<b//86400)
  out[name][yr]=eval(q,pp,w)
print(json.dumps(out))
