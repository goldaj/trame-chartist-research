from pathlib import Path
import sys,hashlib,json
from datetime import datetime
import numpy as np
import openpyxl
from scipy.special import expit
from scipy.optimize import minimize
import csv
gs=Path(sys.argv[1]);rs=Path(sys.argv[2])
rows=json.loads(gs.read_text())
assert len(rows)==4309 and rows[-1][0]=='2021-12-31'
dates=np.array([v[0] for v in rows],dtype='datetime64[D]'); prices=np.array([v[1] for v in rows])
D={}
with rs.open() as src:
 for z in csv.DictReader(src):
    dd=datetime.strptime(z['Date'],'%m/%d/%y').date()
    if dd.year>=2021 or any(z[k] in ('','N/A') for k in ('5 YR','10 YR','30 YR')):continue
    D[np.datetime64(dd)]=[float(z[k]) for k in ('5 YR','10 YR','30 YR')]
day=np.asarray(sorted(D));V=np.asarray([D[x] for x in day]);assert len(day)>2000 and day.max()<np.datetime64('2021')
pr=np.log(np.asarray(prices));r=np.diff(pr)
# Origin at the last of ten fully observed returns.
origin=np.arange(10,len(pr)-1)
ok=np.diff(dates).astype(int);origin=origin[np.all(ok[origin[:,None]-np.arange(10,-1,-1)]<=5,axis=1)]
R=r[origin[:,None]-np.arange(10,0,-1)]
y=r[origin]>0
o=dates[origin];t=dates[origin+1];M=o.astype('datetime64[M]')
U=np.column_stack([R[:,-1],R[:,-3:].sum(1),R.sum(1),R.std(1)])
def process(w):
 h=[0];last={0:0};out=[None,None]
 for i,v in enumerate(w,1):
  x=h[-1]+v;h.append(x)
  if x in last:
   j=last[x]; mid=[z-x for z in h[j+1:i]]
   if mid:
    area=sum(mid); A=int(area>0)-int(area<0); close=int(v>0)-int(v<0)
    if out[1] is None:out[1]=(A,close,0,i)
    nonzero=[z for z in mid if z]
    if min(mid)<0<max(mid) and out[0] is None:
     jump=next(z for z in nonzero[1:] if z*nonzero[0]<0)
     out[0]=(A,close,int(jump>0)-int(jump<0),i)
  last[x]=i
 return [r if r is not None else (0,0,0,0) for r in out]
assert process([-1,2,1,-2])[0]==(1,-1,1,4)
assert process([-1,1,1,-1])[0][3]==0

def fit(F,tr):
 mu=F[tr].mean(0);sd=F[tr].std(0);sd[sd==0]=1
 A=np.c_[np.ones(len(F)),(F-mu)/sd]; Z=A[tr];Y=y[tr];w=np.where(Y,.5/Y.mean(),.5/(1-Y.mean()))
 def calc(c):
  l=Z@c; C=c.copy();C[0]=0
  return np.mean(w*(np.logaddexp(0,l)-Y*l))+.03*(C@C),Z.T@(w*(expit(l)-Y))/len(Y)+.06*C
 f=minimize(calc,np.zeros(A.shape[1]),method='BFGS',jac=True,tol=1e-8);assert f.success or np.linalg.norm(f.jac)<1e-6
 return expit(A@f.x)
def score(w,p,base):
 z=p>.5
 x=(z==y).astype(int)-(base==y).astype(int)
 def v(a):
  return [x[a&(y==c)].sum() for c in (0,1)]+[sum(a&(y==c)) for c in (0,1)]
 N=np.array([v(w&(M==k)) for k in np.unique(M[w])]);g=np.random.default_rng(42);g=N[g.integers(len(N),size=(4096,len(N)))].sum(1);g=g[np.all(g[:,2:]>0,axis=1)]
 return dict(n=int(w.sum()),ba=float(np.mean([np.mean((z==y)[w&(y==k)]) for k in (0,1)])),brier=float(np.square(p[w]-y[w]).mean()) if np.min(p)>0 and np.max(p)<1 else None,repairs=int(sum(w&(x>0))),harms=int(sum(w&(x<0))),q05=float(np.quantile(50*np.sum(g[:,:2]/g[:,2:],axis=1),.05)))
i0=np.searchsorted(day,o,side='left')-1
good=(i0>=6)&(o<=day[-1])
ix=np.maximum(i0,6);assert np.all(day[ix[good]]<o[good])
def level(i):return V[i,1:2]
def change(i):return np.c_[level(i),V[i,1]-V[i-1,1],V[i,1]-V[i-5,1]]
def curve(i):return np.c_[change(i),V[i,2]-V[i,0],V[i]-V[i-5]]
tr=good&(o>=np.datetime64('2012'))&(t<np.datetime64('2016'))
base=fit(U,tr)
arms=dict(base=base,level=fit(np.c_[U,level(ix)],tr),change=fit(np.c_[U,change(ix)],tr),curve=fit(np.c_[U,curve(ix)],tr),lag=fit(np.c_[U,curve(ix-1)],tr))
out={}
for lbl,lo,hi in [('2016-18','2016','2019'),('2019-20','2019','2021')]:
    m=good&(o>=np.datetime64(lo))&(t<np.datetime64(hi))
    out[lbl]={k:score(m,v,base>.5) for k,v in arms.items()}
print(json.dumps(dict(gld_pre2022_sha=hashlib.sha256(gs.read_bytes()).hexdigest(),rates_sha=hashlib.sha256(rs.read_bytes()).hexdigest(),train=int(sum(tr)),results=out),indent=2))

