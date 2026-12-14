import sys,hashlib,re,json
from pathlib import Path
from collections import Counter
import openpyxl
f=Path(sys.argv[1]);pf=Path(sys.argv[2]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="925b1b3698a0954c6747281c1c078986e5be5530fa55c61bd36093927988639d"
w=openpyxl.load_workbook(f,read_only=True,data_only=True,keep_links=False)
s=w.active;h=next(s.values)
selected=[]
for i,x in enumerate(h):
 m=re.fullmatch(r'M2(1[7-9]|2[01])Q([1-4])',x or '')
 if m:selected.append((i,2000+int(m[1]),3*int(m[2])-1))
assert len(selected)==20
tab={i:{} for i,_,_ in selected}
for row in s.iter_rows(min_row=2,max_col=selected[-1][0]+1,values_only=True):
 y,m=map(int,row[0].split(':'))
 if y>=2022:break
 if y<2015:continue
 for i,_,_ in selected:
  v=row[i]
  if isinstance(v,(int,float)):
   assert v>0
   tab[i][12*y+m]=v


from math import log
from datetime import datetime,timezone
import numpy as np
from scipy.special import logit,expit
from scipy.optimize import minimize
D=[];prior=None
for i,y0,m in selected:
 x=tab[i];k=max(x)
 r3=4*log(x[k]/x[k-3]);r12=log(x[k]/x[k-12]);acc=r3-4*log(x[k-3]/x[k-6])
 if prior is not None:D.append((int(datetime(y0,m,15,tzinfo=timezone.utc).timestamp())//86400+2,r3,r12,acc,prior))
 prior=r3
arr=np.array(D)
assert hashlib.sha256(pf.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
z=np.load(pf);t=z['t'];assert (t<1640995200).all()
o=t//86400-1
i=np.searchsorted(arr[:,0],o,side='right')-1
assert np.all(arr[i[i>=0],0]<=o[i>=0])
age=o-arr[i,0]; ok=((i>=0)&(age<=110))
p=z['additive'];s=z['prior'];B=p>s;y=z['y'].astype(bool);l=logit(np.clip(p,1e-8,1-1e-8))
T=(t<1577836800)&ok
groupn=np.bincount(i[T],minlength=len(arr))
tw=1/groupn[i[T]];tw/=tw.sum()
months=o.astype('datetime64[D]').astype('datetime64[M]')
def eval(q,p1,w):
 b=q!=B;f=w&b&(q==y);h=w&b&(q!=y)
 Z=np.array([[sum(j&f&(y==c))-sum(j&h&(y==c)) for c in (0,1)]+[sum(j&(y==c)) for c in (0,1)] for k in np.unique(i[w]) for j in [w&(i==k)]])
 R=Z[np.random.default_rng(42).integers(0,len(Z),(4096,len(Z)))].sum(1); R=R[(R[:,2:]>0).all(1)]
 return dict(n=int(w.sum()),covered=int(sum(w&ok)),episodes=len(np.unique(i[w&ok])),ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),brier=float(np.square(p1[w]-y[w]).mean()),repairs=int(f.sum()),harms=int(h.sum()),q05_delta_pp=float(np.quantile(50*(R[:,:2]/R[:,2:]).sum(1),.05)))
out={'train_episodes':int(sum(groupn>0))}
for name, raw in [('base',None),('r3',arr[i,1]),('r12',arr[i,2]),('acc',arr[i,3]),('age',age),('lag',arr[i,4])]:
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
