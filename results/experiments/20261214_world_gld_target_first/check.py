from pathlib import Path
import sys,hashlib,json
from datetime import datetime
import numpy as np
import openpyxl
from scipy.special import expit
from scipy.optimize import minimize
source=Path(sys.argv[1]);assert hashlib.sha256(source.read_bytes()).hexdigest()=='6a36fe1257fe1ecc8c38c55a1bf871948206760c76d2f4ff6ab797406095a23f'
sheet=openpyxl.load_workbook(source,read_only=True,data_only=True)['US GLD Historical Archive']
assert next(sheet.values)[:2]==('Date','Closing Price')
days=[]; low=np.datetime64('2022-01-01')
def date(x):return np.datetime64(datetime.strptime(x,'%d-%b-%Y').date())
for (d,) in sheet.iter_rows(min_row=2,max_col=1,values_only=True):
 if date(d)>=low:break
 days.append(date(d))
prices=[]; sessions=[]; holidays=0
for i,(d,v) in enumerate(sheet.iter_rows(min_row=2,max_row=1+len(days),max_col=2,values_only=True)):
 assert date(d)==days[i]
 if v=='US Holiday':holidays+=1;continue
 assert isinstance(v,(float,int)) and v>0
 prices.append(v);sessions.append(days[i])
dates=np.array(sessions);assert np.all(np.diff(dates)>np.timedelta64(0,'D')) and dates[-1]<low
assert all(d.astype(object).weekday()<5 for d in dates)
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
out={}
for lbl,from_,cut in [('long','2005','2015'),('recent','2015','2019')]:
 tr=(o>=np.datetime64(from_))&(t<np.datetime64(cut))
 V=R[:,-8:];W=np.sign(V).astype(int)*(1+(abs(V)>np.median(abs(V[tr]))))
 Z=np.array([process(w) for w in W.tolist()])
 base=fit(U,tr)
 arms={'base':base,'majority':np.full(len(y),0.5),'persistence':(R[:,-1]>0).astype(float),'strict':fit(np.c_[U,Z[:,0,0]],tr),'first_any':fit(np.c_[U,Z[:,1,0]],tr)}
 out[lbl]={'train':int(sum(tr))}
 for part,lo,hi in [('2015-18','2015','2019'),('2019-21','2019','2022')]:
  if lo<cut:continue
  w=(o>=np.datetime64(lo))&(t<np.datetime64(hi))
  out[lbl][part]={k:score(w,p,base>.5) for k,p in arms.items()}|{'strict_n':int(sum(Z[w,0,3]>0)),'first_n':int(sum(Z[w,1,3]>0))}
print(json.dumps(dict(pre2022_rows=len(days),sessions=len(sessions),holidays=holidays,eligible=len(origin),start=str(dates[0]),end=str(dates[-1]),out=out)))
