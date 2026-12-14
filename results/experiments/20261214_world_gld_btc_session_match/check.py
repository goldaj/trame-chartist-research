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
B=Path(sys.argv[2])
hashes=['4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e','5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822','0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c','cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532','3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70']
stamps=(pd.DatetimeIndex(dates)+pd.Timedelta(hours=17)).tz_localize('America/New_York').tz_convert('UTC')-pd.Timedelta(minutes=1)
assert set(stamps.hour)=={20,21} and set(stamps.minute)=={59}
keys=stamps.to_numpy(dtype='datetime64[s]').astype('int64');kmap=set(keys);price={}
for yr,h in zip(range(2017,2022),hashes):
 pth=B/f'BTCUSD_bitstamp_1min_{yr}.csv.gz';assert hashlib.sha256(pth.read_bytes()).hexdigest()==h
 tab=pd.read_csv(pth,usecols=['datetime_utc','close'])
 ts=pd.to_datetime(tab.datetime_utc,utc=True).to_numpy(dtype='datetime64[s]').astype('int64')
 assert np.all(np.diff(ts)>0) and max(ts)<1640995200 and np.all(ts%60==0)
 filt=np.isin(ts,keys)
 for a,v in zip(ts[filt],tab.close.to_numpy()[filt]):
  assert a not in price and a in kmap and v>0
  price[a]=v
G=np.asarray(prices);C=np.array([price.get(k,np.nan) for k in keys])
origin=np.arange(10,len(G)-1);i=origin[:,None]-np.arange(10,-2,-1)
valid=np.isfinite(C[i]).all(1)&np.all(np.diff(dates[i],axis=1).astype(int)<=5,axis=1)
origin=origin[valid];o=dates[origin];t=dates[origin+1];M=o.astype('datetime64[M]')
train=(o>=np.datetime64('2017'))&(t<np.datetime64('2019'));test=(o>=np.datetime64('2019'))&(t<np.datetime64('2022'))
assert train.any() and test.any()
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
 return dict(n=int(w.sum()),ba=float(np.mean([np.mean((z==y)[w&(y==k)]) for k in (0,1)])),brier=float(np.square(p[w]-y[w]).mean()) if np.min(p)>0 and np.max(p)<1 else None,repairs=int(sum(w&(x>0))),harms=int(sum(w&(x<0))),q05=float(np.quantile(50*np.sum(g[:,:2]/g[:,2:],axis=1),.05)),q95=float(np.quantile(50*np.sum(g[:,:2]/g[:,2:],axis=1),.95)))
out={}
for lbl,P in [('GLD',G),('BTC',C)]:
 r=np.diff(np.log(P));R=r[origin[:,None]-np.arange(10,0,-1)]
 assert np.isfinite(R).all()
 y=r[origin]>0
 U=np.column_stack([R[:,-1],R[:,-3:].sum(1),R.sum(1),R.std(1)])
 V=R[:,-8:];W=np.sign(V).astype(int)*(1+(abs(V)>np.median(abs(V[train]))))
 Z=np.array([process(v) for v in W.tolist()])
 base=fit(U,train);strict=fit(np.c_[U,Z[:,0,0]],train)
 out[lbl]={}
 for nm,w in [('total',test),('one_day',test&((t-o).astype(int)==1)),('multi_day',test&((t-o).astype(int)>1))]:
  out[lbl][nm]={k:score(w,p,base>.5) for k,p in [('base',base),('strict',strict),('const',np.full(len(y),.5)),('persist',(R[:,-1]>0).astype(float))]}|{'emissions':int(sum(w&(Z[:,0,3]>0)))}
print(json.dumps(dict(train=int(sum(train)),n=int(sum(test)),min_train=str(min(o[train])),out=out)))
