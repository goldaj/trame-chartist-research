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
sem=[]
for yr in range(2016,2022):
 g=pd.read_csv(root/'input'/f'BTCUSD_bitstamp_1min_{yr}.csv.gz',usecols=['datetime_utc','open','high','low','close','volume'])
 g['t']=pd.to_datetime(g.pop('datetime_utc'),utc=True).astype('int64')//10**9
 assert (g['t'].diff().iloc[1:]>0).all() and (g['t']%60==0).all()
 assert g['t'].min()>=at(yr) and g['t'].max()<at(yr+1)
 assert np.isfinite(g).all().all() and (g.low>0).all() and (g.volume>=0).all()
 q=g.groupby(g['t']//3600*3600).agg(close=('close','last'),high=('high','max'),low=('low','min'),volume=('volume','sum'),n=('t','size'))
 annual.append(q[q.n==60].drop(columns='n'))
 h=g.t//3600*3600; first=(g.t%3600)==0
 lp=np.log(g.close)
 minute=np.where(first,lp-np.log(g.open),lp-lp.shift())
 sq=minute**2
 vv=pd.DataFrame({'h':h,'late':(g.t%3600)>=1800,'SS':sq,'Ssigned':np.sign(minute)*sq}).groupby(['h','late']).sum().unstack()
 s0=vv[('SS',False)].to_numpy(); s1=vv[('SS',True)].to_numpy()
 x0=vv[('Ssigned',False)].to_numpy(); x1=vv[('Ssigned',True)].to_numpy()
 ratio=lambda n,d:np.divide(n,d,out=np.zeros_like(n),where=d>0)
 sem.append(pd.DataFrame({'accel':ratio(x1,s1)-ratio(x0,s0),'whole':ratio(x1+x0,s1+s0)},index=vv.index).loc[q.index[q.n==60]])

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
F=pd.concat(sem).reindex(t-7200).to_numpy()
assert np.isfinite(F).all()
cut=z['cut'][ok]; prior=z['prior'][ok]
from scipy.special import logit
off=logit(cut)-logit(prior)
assert np.array_equal(off>0,direction)
rng=np.random.default_rng(20261217)
def train(col,g):
 use=tr&g
 coef=minimize(lambda b:np.sum(np.logaddexp(0,off[use]+col[use]*b[0])-y[use]*(off[use]+col[use]*b[0]))+.5*b[0]**2,
               [0.],method='BFGS',tol=1e-6)
 # Numerical gradient precision can trigger a false optimizer warning; verify analytic score.
 u=off[use]+coef.x[0]*col[use]
 assert abs(np.sum(col[use]*(expit(u)-y[use]))+coef.x[0])<.001
 return float(coef.x[0])
def evaluate(pred,g):
 d=(pred==y).astype(int)-(direction==y).astype(int)
 f=g&(pred!=direction)
 weeks=(t[g]//604800)
 _,i=np.unique(weeks,return_inverse=True)
 vals=lambda w:np.bincount(i,weights=w[g])
 u,v,w,x=vals(d*y),vals(d*~y),vals(y),vals(~y)
 rg=np.random.default_rng(6326)
 ix=rg.integers(len(u),size=(2048,len(u)))
 boot=50*(u[ix].sum(1)/w[ix].sum(1)+v[ix].sum(1)/x[ix].sum(1))
 bal=lambda a:50*(a[(g&y)].mean()+(~a[g&~y]).mean())
 return dict(n=int(g.sum()),flips=int(f.sum()),repairs=int((g&(d>0)).sum()),
 harms=int((g&(d<0)).sum()),cut_ba=bal(direction),candidate_ba=bal(pred),
 ci=np.quantile(boot,[.025,.975]).tolist())
variants={}
for j,k in enumerate(['accel','whole']):
 for gate in [False,True]:
  eligible=flag if gate else np.ones(len(t),bool)
  beta=train(F[:,j],eligible)
  pred=np.where(eligible,(off+F[:,j]*beta)>0,direction)
  variants[k+('_gate' if gate else '_all')]=dict(beta=beta,groups=[evaluate(pred,m) for m in [te,(t>=at(2020))&(t<at(2021)),t>=at(2021)]])
print(json.dumps(dict(eligible=len(t),variants=variants),indent=2))
