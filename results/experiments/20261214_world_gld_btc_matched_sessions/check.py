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
import pandas as pd
from zoneinfo import ZoneInfo
from datetime import time
root=Path(sys.argv[2])
hashes=['e5b3cc33ea278777052e7ca405eb7d937571df40dd48fe9fd2ae46e69699b8c3','c8cd9b559355101b5c7d17d55e6334c9c243c022efadb692356f4fb2693d7335','4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e','5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822','0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c','cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532','3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70']
utc_bank={}
for yr,h0 in zip(range(2015,2022),hashes):
 f=root/f'BTCUSD_bitstamp_1min_{yr}.csv.gz';assert hashlib.sha256(f.read_bytes()).hexdigest()==h0
 q=pd.read_csv(f,usecols=['datetime_utc','close'])
 clock=pd.to_datetime(q.datetime_utc,utc=True).to_numpy(dtype='datetime64[s]').astype('int64')
 assert np.all(np.diff(clock)>0) and max(clock)<1640995200 and np.all(clock%60==0)
 # The requested civil time is either 20:00 or 21:00 UTC.
 w=(clock%(24*3600)>=20*3600-5*60)&(clock%(24*3600)<21*3600)
 utc_bank.update(zip(clock[w],q.close.to_numpy()[w]))
NY=ZoneInfo('America/New_York')
anchors=[int(datetime.combine(d.astype(object),time(16),tzinfo=NY).timestamp()) for d in dates]
btc=np.array([utc_bank[t-60] if all(t-b*60 in utc_bank for b in range(1,6)) else np.nan for t in anchors])
origin=np.arange(10,len(dates)-1)
ok=np.diff(dates).astype(int);ix=origin[:,None]-np.arange(10,-2,-1)
origin=origin[np.all(ok[origin[:,None]-np.arange(10,-1,-1)]<=5,axis=1)&np.isfinite(btc[ix]).all(1)]
o=dates[origin];t=dates[origin+1];M=o.astype('datetime64[M]')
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
train=(o>=np.datetime64('2015'))&(t<np.datetime64('2019'));w=(o>=np.datetime64('2019'))&(t<np.datetime64('2022'))
assert 950<=sum(train)<=1005 and 730<=sum(w)<=756 and max(t[train])<min(o[w])
out={}
for lbl,price in [('GLD',prices),('BTC_on_GLD_clock',btc)]:
 r=np.diff(np.log(np.asarray(price)));R=r[origin[:,None]-np.arange(10,0,-1)];y=r[origin]>0
 assert np.isfinite(R).all()
 U=np.column_stack([R[:,-1],R[:,-3:].sum(1),R.sum(1),R.std(1)])
 V=R[:,-8:];W=np.sign(V).astype(int)*(1+(abs(V)>np.median(abs(V[train]))))
 Z=np.array([process(v) for v in W.tolist()]);base=fit(U,train)
 arms={'returns':base,'strict':fit(np.c_[U,Z[:,0,0]],train),'first':fit(np.c_[U,Z[:,1,0]],train)}
 out[lbl]={'train':int(sum(train)),'strict_emissions':int(sum(w&(Z[:,0,3]>0))),
     'arms':{k:score(w,p,base>.5) for k,p in arms.items()}}
print(json.dumps(out))
