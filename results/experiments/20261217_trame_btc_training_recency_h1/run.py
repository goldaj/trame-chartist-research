"""Fixed H+1 BTC predictor: chronological training-window comparison."""
import hashlib,json,sys
from pathlib import Path
import numpy as np,pandas as pd
from scipy.special import expit,logit
root=Path(sys.argv[1])
bank=Path(sys.argv[2])
assert hashlib.sha256(bank.read_bytes()).hexdigest()=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
b=np.load(bank)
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
age=(at(2020)-t)/(365.25*86400)
models={'recent':(tr_recent,None),'uniform':(pool,None),
        'half_0p5y':(pool,.5),'half_1y':(pool,1.),'half_2y':(pool,2.)}
def fit(use,h):
 w=np.ones(use.sum()) if h is None else np.exp2(-age[use]/h)
 w=w/w.mean()
 m=np.average(X[use],axis=0,weights=w)
 s=np.sqrt(np.average((X[use]-m)**2,axis=0,weights=w))
 Z=np.c_[np.ones(len(X)),np.clip((X-m)/s,-8,8)]
 W=Z[use];yy=y[use].astype(float)
 def obj(b):
  z=W@b
  return np.mean(w*(np.logaddexp(0,z)-yy*z))+np.sum(b[1:]**2)/(2*len(W)),W.T@(w*(expit(z)-yy))/len(W)+np.r_[0,b[1:]]/len(W)
 opt=minimize(obj,np.zeros(Z.shape[1]),method='L-BFGS-B',jac=True,options={'ftol':1e-13,'gtol':1e-9})
 assert opt.success
 p=expit(Z@opt.x);prior=np.average(yy,weights=w)
 return p,p>prior,float(w.sum()**2/np.dot(w,w))
pred={k:fit(*v) for k,v in models.items()}
cut=np.zeros(len(t),bool);cut_prob=np.full(len(t),0.5)
ti,bi=np.nonzero(np.isin(t,b['t']))[0],np.nonzero(np.isin(b['t'],t))[0]
assert np.array_equal(t[ti],b['t'][bi])
agree=y[ti]==b['y'][bi]
assert agree.all(),int((~agree).sum())
cut_prob[ti]=b['cut'][bi];cut[ti]=cut_prob[ti]>b['prior'][bi]
matched=np.isin(t,b['t'])&(t>=at(2020))
def out(p,dd,g,base):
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
groups=[matched,matched&(t<at(2021)),matched&(t>=at(2021))]
recent=pred['recent'][1]
result={k:dict(train_n=int(models[k][0].sum()),weight_effective_n=ess,groups=[
    dict(versus_recent=out(p,d,g,recent),versus_cut=out(p,d,g,cut)) for g in groups]) for k,(p,d,ess) in pred.items()}
result['cut']=[out(cut_prob,cut,g,cut) for g in groups]
print(json.dumps(result,indent=2))
