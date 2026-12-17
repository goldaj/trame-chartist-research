"""H+1 volume-peak lead/lag feature with matched time controls."""
import hashlib,json,sys
from pathlib import Path
import numpy as np,pandas as pd
from scipy.special import expit,logit
from scipy.optimize import brentq
root,bank=map(Path,sys.argv[1:3])
assert hashlib.sha256(bank.read_bytes()).hexdigest()=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
z=np.load(bank);t=z['t']; y=z['y'].astype(bool); base=z['cut']>z['prior']
at=lambda yr:int(np.datetime64(f'{yr}-01-01','s').astype(int))
assert t.min()>=at(2017) and t.max()<at(2022) and np.all(t%3600==0)
vals=np.zeros((len(t),3)); g=np.zeros(len(t),bool)
for yr in range(2016,2022):
 a=pd.read_csv(root/'input'/f'BTCUSD_bitstamp_1min_{yr}.csv.gz',usecols=['datetime_utc','open','close','volume'])
 ts=pd.to_datetime(a.pop('datetime_utc'),utc=True).astype('int64').to_numpy()//10**9
 assert np.all(np.diff(ts)>0) and np.all(ts%60==0) and at(yr)<=ts[0]<=ts[-1]<at(yr+1)
 assert np.isfinite(a).all().all() and (a[['open','close']]>0).all().all() and (a.volume>=0).all()
 hr, ix, n=np.unique(ts//3600,return_index=True,return_counts=True)
 full=n==60; hr=hr[full]; ix=ix[full]
 idx=ix[:,None]+np.arange(60)
 assert np.array_equal(ts[idx],hr[:,None]*3600+np.arange(60)*60)
 tbar=hr*3600+7200
 j=np.flatnonzero(np.isin(tbar,t)); dest=np.flatnonzero(np.isin(t,tbar))
 assert np.array_equal(tbar[j],t[dest]) and not g[dest].any()
 r=np.diff(np.c_[np.log(a.open.to_numpy()[ix[j]]),np.log(a.close.to_numpy()[idx[j]])],axis=1)
 vol=a.volume.to_numpy()[idx[j]]
 g[dest]=vol.sum(1)>0
 den=np.sqrt((r*r).sum(1)); den=np.where(den>0,den,1)
 rows=np.arange(len(dest))[:,None]
 def feature(peak):
  q=np.argmax(peak[:,10:50],axis=1)[:,None]+10
  before=r[rows,q+np.arange(-5,0)].sum(1)
  after=r[rows,q+np.arange(1,6)].sum(1)
  return (after-before)/den
 vals[dest]=np.c_[feature(vol),feature(np.roll(vol,7,axis=1)),feature(np.abs(r))]
tr=g&(t<at(2020));te=t>=at(2020)
off=logit(z['cut'])-logit(z['prior']); assert np.array_equal(off>0,base)
def score(feature):
 f=(feature-feature[tr].mean())/feature[tr].std()
 def dg(b):return np.sum(f[tr]*(expit(off[tr]+b*f[tr])-y[tr]))+b
 beta=brentq(dg,-100,100)
 pred=np.where(g,(off+f*beta)>0,base)
 d=(pred==y).astype(int)-(base==y).astype(int)
 def measure(q):
  def ba(u):return 50*(u[q&y].mean()+(~u[q&~y]).mean())
  _,gid=np.unique(t[q]//604800,return_inverse=True)
  agg=lambda x:np.bincount(gid,weights=x[q])
  aa,bb,cc,dd=agg(d*y),agg(d*~y),agg(y),agg(~y)
  sample=np.random.default_rng(16621).integers(len(aa),size=(4096,len(aa)))
  b=50*(aa[sample].sum(1)/cc[sample].sum(1)+bb[sample].sum(1)/dd[sample].sum(1))
  return dict(n=int(q.sum()),active=int((q&g).sum()),repairs=int((q&(d>0)).sum()),
      harms=int((q&(d<0)).sum()),CUT=ba(base),candidate=ba(pred),paired_ci=np.quantile(b,[.025,.975]).tolist())
 return dict(beta=beta,groups=[measure(q) for q in [te,(t>=at(2020))&(t<at(2021)),t>=at(2021),te&g]])
out={k:score(vals[:,i]) for i,k in enumerate(['volume_peak','rotated_volume','price_peak'])}
out.update(train_complete=int(tr.sum()),monitor_complete=int((te&g).sum()))
print(json.dumps(out,indent=2))
