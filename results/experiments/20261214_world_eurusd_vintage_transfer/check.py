from datetime import datetime, date, time, timedelta, timezone
from zoneinfo import ZoneInfo
from pathlib import Path
from io import TextIOWrapper
from collections import Counter
import csv, zipfile, json, hashlib, sys
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize
H=3600;D=24*H
def read(yr,expected):
 f=Path(sys.argv[1])/f'EURUSD-M1-{yr}.zip'; sha=hashlib.sha256(f.read_bytes()).hexdigest()
 assert sha==expected
 EST=timezone(timedelta(hours=-5));NY=ZoneInfo('America/New_York')
 start=int(datetime(yr,1,1,tzinfo=timezone.utc).timestamp());stop=int(datetime(yr+1,1,1,tzinfo=timezone.utc).timestamp())
 clk={};minutes=set();prev=-1;excluded=0;seen={};duplicates=0;reversals=0;maxnew=-1
 with zipfile.ZipFile(f) as z:
  assert z.testzip() is None
  names=[n for n in z.namelist() if n.endswith('.csv')];assert len(names)==1
  with z.open(names[0]) as r:
   for row in csv.reader(TextIOWrapper(r),delimiter=';'):
    assert len(row)==6
    t=int(datetime.strptime(row[0],'%Y%m%d %H%M%S').replace(tzinfo=EST).timestamp())
    if not start<=t<stop:excluded+=1;continue
    assert t%60==0
    reversals+=int(t<prev)
    prev=t
    if t in seen:
     assert tuple(row[1:])==seen[t];duplicates+=1;continue
    assert t>maxnew
    maxnew=t;seen[t]=tuple(row[1:])
    minutes.add(t);clk[t]=float(row[4]);assert clk[t]>0
 
 hist=Counter(t//H for t in clk)
 hourly=list(range(start+H,stop,H))
 h={t:clk[t-60] for t in hourly if hist[t//H-1]==60}
 days=[date(yr,1,1)+timedelta(days=k) for k in range((date(yr+1,1,1)-date(yr,1,1)).days) if (date(yr,1,1)+timedelta(days=k)).weekday()<5]
 anchors=[int(datetime.combine(d,time(16),tzinfo=NY).timestamp()) for d in days]
 a={t:clk[t-60] for t in anchors if all(t-i*60 in clk for i in range(1,6))}
 assert duplicates==60 and reversals==1 and excluded==0
 return {'H1':(hourly,h),'D1':(anchors,a)}
case={}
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


hashes=['221fa4e0db549f48719273979ea4b1a2b0877f45f1147a8416ff8bbd055f5491','38efbafce27f0e15df0006cc413cc02a68a18cada4f3b99e9afd42e17dd2ff2c','64af4aa52958685a6889cfa15df400c62dc6ad543cf6ea10a13a0d3a7e01a563']
rows={k:[] for k in ('H1','D1')}
for yr,sha in zip((2019,2020,2021),hashes):
 for freq,(grid,pool) in read(yr,sha).items():
  z0=[grid[j-10:j+2] for j in range(10,len(grid)-1) if all(t in pool for t in grid[j-10:j+2])]
  if freq=='H1':assert all(all(b0-a0==H for a0,b0 in zip(r,r[1:])) for r in z0)
  rows[freq].extend((yr,r[-2],r[-1],[pool[t] for t in r]) for r in z0)
for freq,z0 in rows.items():
 yr,o,t=[np.array([r[i] for r in z0]) for i in range(3)]
 assert np.all(t>o) and max(t)<1640995200 and np.all(np.diff(o)>0)
 R0=np.diff(np.log(np.array([r[-1] for r in z0])),axis=1);R,y=R0[:,:10],R0[:,10]>0
 M=o.astype('datetime64[s]').astype('datetime64[M]')
 n=min(sum(yr==2019),sum(yr==2020)); w=yr==2021
 U=np.column_stack([R[:,-1],R[:,-3:].sum(1),R.sum(1),R.std(1)])
 def latest(k):
  q=np.zeros(len(y),bool);q[np.flatnonzero(yr==k)[-n:]]=True;return q
 core=fit(U,latest(2020))>.5; out={'n_test':int(sum(w)),'matched_n':int(n), 'raw_year_n': [int(sum(yr==k)) for k in (2019,2020,2021)],'versions':{}}
 for name,tr in [('2019_match',latest(2019)),('2020_match',latest(2020)),('2019_and_2020',yr<=2020)]:
  assert max(t[tr])<min(o[w])
  V=R[:,-8:];W=np.sign(V).astype(int)*(1+(abs(V)>np.median(abs(V[tr])))); Z=np.array([process(v) for v in W.tolist()])
  base=fit(U,tr)
  arms={'base':base,'strict':fit(np.c_[U,Z[:,0,0]],tr),'first':fit(np.c_[U,Z[:,1,0]],tr)}
  out['versions'][name]={'n':int(sum(tr)),'strict_n':int(sum(w&(Z[:,0,3]>0))),'first_n':int(sum(w&(Z[:,1,3]>0))),
     'arms':{x:score(w,p,core)|{'vs_same_fit_ba_pp':100*(score(w,p,base>.5)['ba']-score(w,base,base>.5)['ba'])} for x,p in arms.items()}}
 case[freq]=out
print(json.dumps(case))
