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

p,flag=fit(X)
q,_=fit(X[:,:1])
exclusions={'t','y','prior','cut','constant'}
seen={direction[tr].tobytes()}
votes={}
for k in sorted(set(z.files)-exclusions):
 v=z[k][ok]>z['prior'][ok]
 if v[tr].all() or (~v[tr]).all() or v[tr].tobytes() in seen:continue
 seen.add(v[tr].tobytes()); votes[k]=v
votes=np.array(list(votes.values()))
disagree=votes!=direction
error=direction!=y
offered=disagree.any(axis=0)
assert len(votes)>0
def measure(g,scope):
 wrong=g&error
 available=g&offered
 repair=available&error
 harm=available&~error
 n=int(g.sum())
 npos,nneg=(scope&y).sum(),(scope&~y).sum()
 pp=lambda s:50*((s&y).sum()/npos+(s&~y).sum()/nneg)
 return dict(n=n,errors=int(wrong.sum()),available=int(available.sum()),repairs=int(repair.sum()),harms=int(harm.sum()),oracle_pp=pp(repair),always_switch_pp=pp(repair)-pp(harm))
rows={}
year_masks={}
for year in [2020,2021]:
 g=(t>=at(year))&(t<at(year+1))
 selected=g&flag
 by_prior=np.zeros(len(t),bool)
 idx=np.flatnonzero(g)
 by_prior[idx[np.argsort(-q[idx],kind='stable')[:selected.sum()]]]=True
 year_masks[year]=by_prior
 rows[year]={'gate':measure(selected,g),'outside':measure(g&~flag,g),
             'previous_move_equal_count':measure(by_prior,g),'full':measure(g,g)}
g=t>=at(2020)
rows['pooled']={'gate':measure(g&flag,g),'outside':measure(g&~flag,g),
                'previous_move_equal_count':measure(year_masks[2020]|year_masks[2021],g),
                'full':measure(g,g),
                'CUT_balanced_accuracy':50*(direction[g&y].mean()+(~direction[g&~y]).mean())}
print(json.dumps(dict(nonconstant_train_distinct=len(votes),rows=rows),indent=2))
