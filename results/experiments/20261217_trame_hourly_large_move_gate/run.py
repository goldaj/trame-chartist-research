"""Predict a movement-size flag, then only audit the unchanged direction model."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.special import expit
from scipy.optimize import minimize
from scipy.stats import rankdata
root=Path(sys.argv[1])
def at(y): return np.datetime64(f'{y}-01-01','s').astype('int64')
annual=[]
for yr in range(2016,2022):
 g=pd.read_csv(root/'input'/f'BTCUSD_bitstamp_1min_{yr}.csv.gz',usecols=['datetime_utc','high','low','close','volume'])
 g['t']=pd.to_datetime(g.pop('datetime_utc'),utc=True).astype('int64')//10**9
 assert (g['t'].diff().iloc[1:]>0).all() and (g['t']%60==0).all()
 assert g['t'].min()>=at(yr) and g['t'].max()<at(yr+1)
 assert np.isfinite(g).all().all() and (g.low>0).all() and (g.volume>=0).all()
 q=g.groupby(g['t']//3600*3600).agg(close=('close','last'),high=('high','max'),low=('low','min'),volume=('volume','sum'),n=('t','size'))
 annual.append(q[q.n==60].drop(columns='n'))
a=pd.concat(annual).reindex(np.arange(at(2016),at(2022),3600))
R=np.log(a.close).diff()
a['abs_r1']=R.abs()
a['range']=np.log(a.high/a.low)
for k in [3,6,24]:a['rms'+str(k)]=np.sqrt((R**2).rolling(k,min_periods=k).mean())
a['vol_ratio']=a.volume/a.volume.shift(1).rolling(24,min_periods=24).mean()
stamp=root/'exotic115'/'private_predictions.npz'
assert hashlib.sha256(stamp.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
z=np.load(stamp)
t=z['t'];assert t.min()>=at(2017) and t.max()<at(2022)
X=a.loc[t-7200,['abs_r1','range','rms3','rms6','rms24','vol_ratio']].to_numpy()
r=R.loc[t-3600].to_numpy()
ok=np.isfinite(X).all(1)&np.isfinite(r)
t=t[ok]; X=X[ok]; r=r[ok]
y=z['y'][ok].astype(bool); direction=z['cut'][ok]>z['prior'][ok]
assert np.array_equal(r>0,y)
tr=t<at(2020); te=~tr
target=np.abs(r)>.00828599746166375
def fit(F):
 Z=(F-F[tr].mean(0))/F[tr].std(0)
 Z=np.c_[np.ones(len(t)),Z]
 U=Z[tr]; yy=target[tr].astype(float)
 def fun(beta):
  u=U@beta
  return np.logaddexp(0,u).sum()-yy@u+beta[1:]@beta[1:]/2,U.T@(expit(u)-yy)+np.r_[0,beta[1:]]
 beta=minimize(fun,np.zeros(Z.shape[1]),method='L-BFGS-B',jac=True,options={'ftol':1e-12})
 assert beta.success
 prob=expit(Z@beta.x)
 return prob,prob>np.quantile(prob[tr],.9)
def metric(g,p,flag):
 n=int(g.sum()); N=int((target&g).sum()); n0=n-N
 auc=(rankdata(p[g])[target[g]].sum()-N*(N+1)/2)/(N*n0)
 f=g&flag; hit=int((f&target).sum())
 def bal(m):
  return 50*(direction[m&y].mean()+(~direction[m&~y]).mean()) if (m&y).any() and (m&~y).any() else None
 return dict(n=n,events=N,event_rate=N/n,auc=float(auc),brier=float(np.square(p[g]-target[g]).mean()),active=int(f.sum()),
             precision=hit/int(f.sum()) if f.any() else None,recall=hit/N if f.any() else None,
             cut_active_ba=float(bal(f)) if bal(f) is not None else None,cut_common_ba=float(bal(g)))
groups=[te,(t>=at(2020))&(t<at(2021)),t>=at(2021)]
models={'prior':(np.full(len(t),target[tr].mean()),np.zeros(len(t),bool)),'previous_move':fit(X[:,:1]),'context':fit(X)}
print(json.dumps(dict(eligible=int(ok.sum()),original=int(len(ok)),
 models={k:[metric(g,p,a) for g in groups] for k,(p,a) in models.items()}),indent=2))
