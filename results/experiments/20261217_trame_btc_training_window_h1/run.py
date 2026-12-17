"""Fixed H+1 BTC predictor: chronological training-window comparison."""
import hashlib,itertools,json,sys
from pathlib import Path
import numpy as np,pandas as pd
from scipy.special import expit,logit
root=Path(sys.argv[1])
def at(y):return int(np.datetime64(f'{y}-01-01','s').astype(int))
annual=[]
for yr in range(2012,2022):
 g=pd.read_csv(root/'input'/f'BTCUSD_bitstamp_1min_{yr}.csv.gz',usecols=['datetime_utc','open','high','low','close','volume'])
 g['t']=pd.to_datetime(g.pop('datetime_utc'),utc=True).astype('int64')//10**9
 assert (g['t'].diff().iloc[1:]>0).all() and (g['t']%60==0).all()
 assert at(yr)<=g.t.min()<=g.t.max()<at(yr+1)
 assert np.isfinite(g).all().all() and (g.low>0).all() and (g.volume>=0).all()
 q=g.groupby(g.t//3600*3600).agg(open=('open','first'),close=('close','last'),high=('high','max'),low=('low','min'),volume=('volume','sum'),n=('t','size'))
 annual.append(q[q.n==60].drop(columns='n'))
a=pd.concat(annual).reindex(np.arange(at(2012),at(2022),3600))
lc=np.log(a.close); rr=lc.diff()
from scipy.optimize import minimize
raw=np.log(a.high/a.low);sig=rr.shift().rolling(24,min_periods=24).std().replace(0,np.nan)
feat={f'R{k}':lc.diff(k)/(sig*np.sqrt(k)) for k in (1,2,4,8,16)}
feat.update(range=raw/sig,position=(a.close-a.low)/(a.high-a.low).replace(0,np.nan),
  volume=np.log(a.volume.replace(0,np.nan)/a.volume.shift().rolling(24,min_periods=24).mean().replace(0,np.nan)))
t=a.index.to_numpy()+7200
X=pd.DataFrame(feat).to_numpy(); r=rr.reindex(t-3600).to_numpy()
g=np.isfinite(X).all(1)&np.isfinite(r)&(t<at(2022))
t=t[g]; X=X[g]; y=r[g]>0
tr_recent=(t>=at(2017))&(t<at(2020));pool=t<at(2020)
tr_early=(t>=at(2014))&(t<at(2017))
inds=np.flatnonzero(pool);k=int(tr_recent.sum())
equal=np.zeros(len(t),bool);equal[inds[np.linspace(0,len(inds)-1,k).astype(int)]]=True
assert equal.sum()==k
models={'recent_2017_19':tr_recent,'old_2014_16':tr_early,'long_2012_19':pool,'long_equal_rows':equal}
def fit(use):
 m=X[use].mean(0);s=X[use].std(0)
 Z=np.c_[np.ones(len(X)),np.clip((X-m)/s,-8,8)]
 W=Z[use];yy=y[use].astype(float)
 def obj(b):
  z=W@b
  return np.mean(np.logaddexp(0,z)-yy*z)+np.sum(b[1:]**2)/(2*len(W)),W.T@(expit(z)-yy)/len(W)+np.r_[0,b[1:]]/len(W)
 opt=minimize(obj,np.zeros(Z.shape[1]),method='L-BFGS-B',jac=True,options={'ftol':1e-13,'gtol':1e-9})
 assert opt.success
 p=expit(Z@opt.x);prior=yy.mean()
 return p,p>prior
pred={k:fit(v) for k,v in models.items()}
base=pred['recent_2017_19'][1]
def out(p,dd,g):
 d=(dd==y).astype(int)-(base==y).astype(int)
 def ba(u):return 50*(u[g&y].mean()+(~u[g&~y]).mean())
 _,ix=np.unique(t[g]//604800,return_inverse=True)
 F=lambda x:np.bincount(ix,weights=x[g])
 u,v,w,x=F(d*y),F(d*~y),F(y),F(~y)
 sample=np.random.default_rng(4114).integers(len(u),size=(2048,len(u)))
 boot=50*(u[sample].sum(1)/w[sample].sum(1)+v[sample].sum(1)/x[sample].sum(1))
 return dict(n=int(g.sum()),ba=ba(dd),reference_ba=ba(base),repairs=int((g&(d>0)).sum()),
             harms=int((g&(d<0)).sum()),logloss=float(-np.mean(y[g]*np.log(p[g])+(~y[g])*np.log1p(-p[g]))),
             paired_ci=np.quantile(boot,[.025,.975]).tolist())
result={k:dict(train_n=int(models[k].sum()),groups=[out(p,d,g) for g in [
 t>=at(2020),(t>=at(2020))&(t<at(2021)),t>=at(2021)]]) for k,(p,d) in pred.items()}
print(json.dumps(result,indent=2))
