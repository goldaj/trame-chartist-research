import sys,json,hashlib
from pathlib import Path
import numpy as np
D=np.array(['2017-11-24','2018-11-23','2019-11-29','2020-12-28','2020-11-27','2021-11-26','2021-12-23'],dtype='datetime64[D]').astype('datetime64[s]').astype(int)
OUT={}
for hours,key,pin,p in [(1,'cut','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546',sys.argv[1]),(24,'additive','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383',sys.argv[2])]:
 f=Path(p);assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
 z=np.load(f); t=z['t'];assert max(t)<1640995200 and np.all(np.diff(t)>0)
 o=t-hours*3600;err=(z[key]>z['prior'])!=z['y'].astype(bool)
 starts=D+(22*3600 if hours==1 else 86400); h=(24 if hours==1 else 72)*3600
 def idx(i):return np.arange(np.searchsorted(o,i),np.searchsorted(o,i+h),dtype=int)
 assert np.all(np.diff(o)%(hours*3600)==0)
 obs=np.unique(np.concatenate([idx(i) for i in starts]));n=len(obs)
 V=[tuple(idx(x) for x in i+np.array([-14,-7,7,14])*86400 if x>=min(o) and x+h-hours*3600<=max(o)) for i in starts]
 rng=np.random.default_rng(42); sample=[]; reject=0
 for _ in range(4096):
  ix=np.unique(np.concatenate([vv[rng.integers(len(vv))] for vv in V]))
  if len(ix)!=n:reject+=1;continue
  sample.append(int(sum(err[ix])))
 OUT[hours]=dict(n=n,real=int(sum(err[obs])),kept=len(sample),reject=reject,quantiles=np.quantile(sample,[.05,.5,.95]).tolist(),upper_rank=float((sum(x>=sum(err[obs]) for x in sample)+1)/(len(sample)+1)))
print(json.dumps(OUT))
