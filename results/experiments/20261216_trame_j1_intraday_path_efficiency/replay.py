import hashlib, json, sys
from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(sys.argv[1])
LIMIT=1640995200
D=86400
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
pp=ROOT/'daily39/private_predictions.npz'
assert sha(pp)=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
z=np.load(pp); assert np.all(z['t']<LIMIT)
tokens={}; hashes={}
for year in (2019,2020,2021):
 f=ROOT/f'input/BTCUSD_bitstamp_1min_{year}.csv.gz'; hashes[year]=sha(f)
 a=pd.read_csv(f,usecols=['datetime_utc','open','close'])
 ts=pd.to_datetime(a['datetime_utc'],utc=True).astype('int64').to_numpy()//10**9
 assert (ts%60==0).all() and (np.diff(ts)>0).all() and (ts<LIMIT).all()
 p=a['open'].to_numpy(); c=a['close'].to_numpy()
 for i in np.flatnonzero(ts%D==0):
  if i+1439>=len(ts) or ts[i+1439]-ts[i]!=D-60:continue
  if p[i]<=0 or np.any(c[i:i+1440]<=0):continue
  v=np.diff(np.log(np.r_[p[i],c[i:i+1440]])).reshape(2,720)
  if not np.all(np.isfinite(v)):continue
  e=np.abs(v).sum(1)-np.abs(v.sum(1))
  tokens[ts[i]+D]=(int(np.sign(e[1]-e[0])),int(np.sign(v.sum())))
o=(z['t']//D-1)*D
m=np.array([v in tokens and v-D in tokens for v in o])&(o>=1546300800)&(z['t']<LIMIT)
o=o[m]; y=z['y'][m].astype(bool); p=z['additive'][m]>z['prior'][m]
assert np.all(np.diff(o)>0)
tr=o<1609459200; te=~tr
out=dict(ntrain=int(tr.sum()),nmonitor=int(te.sum()),sha=hashes)
if tr.sum()<550 or te.sum()<275:
 print(json.dumps(out|{'status':'coverage_below_protocol'})); sys.exit(0)
assert y[tr].any() and (~y[tr]).any()
w=np.where(y[tr],1/y[tr].sum(),1/(~y[tr]).sum())
yt=y[te]; pt=p[te]; ot=o[te]
half=ot<1625097600
def ba(q,a):return float((q[a].mean()+(~q[~a]).mean())/2)
def suffix(key):
 g={}
 for i,v in zip(np.flatnonzero(tr),w):
  k=(key(o[i]),bool(p[i])); n,x,j=g.get(k,(0,0.,0.))
  g[k]=(n+1,x+v*(not y[i]),j+v*y[i])
 q=pt.copy()
 for j,i in enumerate(np.flatnonzero(te)):
  n,no,yes=g.get((key(o[i]),bool(p[i])),(0,0.,0.))
  if n>=32 and ((p[i] and no>yes) or (not p[i] and yes>no)):q[j]=not p[i]
 return q
rng=np.random.default_rng(20261216); n=len(yt); draws=[]
for _ in range(1000):
 ix=((rng.integers(0,n,(n+13)//14)[:,None]+np.arange(14))%n).ravel()[:n]
 if yt[ix].any() and (~yt[ix]).any():draws.append(ix)
def summar(q):
 return dict(ba=ba(q,yt),delta=ba(q,yt)-ba(pt,yt),repairs=int(((q==yt)&(pt!=yt)).sum()),harms=int(((q!=yt)&(pt==yt)).sum()),ci=np.quantile([ba(q[ix],yt[ix])-ba(pt[ix],yt[ix]) for ix in draws],[.025,.975]).tolist(),half=[ba(q[k],yt[k])-ba(pt[k],yt[k]) for k in (half,~half)])
out.update(ref=ba(pt,yt),origin_start=int(ot.min()),origin_end=int(ot.max()),gaps=int((np.diff(ot)!=D).sum()),short=summar(suffix(lambda o:tokens[o][1])),late=summar(suffix(lambda o:tokens[o-D])),primary=summar(suffix(lambda o:tokens[o])),replicates=len(draws))
print(json.dumps(out))
