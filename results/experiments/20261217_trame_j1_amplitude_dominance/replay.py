import hashlib,json,sys
from pathlib import Path
import numpy as np
import pandas as pd
root=Path(sys.argv[1])
D=86400
reserve=1640995200
fit0=1514764800
monitor=1609459200
hashes={2018:'5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822',2019:'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c',2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
def exact(f,h): assert hashlib.sha256(f.read_bytes()).hexdigest()==h
def sgn(v): return int(np.sign(v)) if abs(v)>1e-12 else 0
A={}
for year,fp in hashes.items():
 f=root/f'input/BTCUSD_bitstamp_1min_{year}.csv.gz';exact(f,fp)
 raw=pd.read_csv(f,usecols=['datetime_utc','open','close'])
 ts=pd.to_datetime(raw.datetime_utc,utc=True).astype('int64').to_numpy()//10**9
 assert (ts%60==0).all() and (np.diff(ts)>0).all() and (ts<reserve).all()
 po=raw.open.to_numpy();pc=raw.close.to_numpy()
 for j in np.flatnonzero(ts%D==0):
  if j+1439>=len(ts) or ts[j+1439]-ts[j]!=D-60:continue
  pp=np.r_[po[j],pc[j+59:j+1440:60]]
  if len(pp)!=25 or not np.isfinite(pp).all() or (pp<=0).any():continue
  d=np.diff(np.log(pp)); pos=d[d>0];neg=-d[d<0]
  q=0;r=0
  if len(pos) and len(neg):
   z=pos[:,None]-neg[None,:]
   q=int(np.sign((z>1e-12).sum()-(z< -1e-12).sum()))
   r=sgn(np.median(pos)-np.median(neg))
  A[ts[j]+D]=(sgn(d.sum()),int(np.sign(np.sign(d).sum())),q,r)
p=root/'daily39/private_predictions.npz';exact(p,'2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383')
z=np.load(p);t=z['t'];assert (t<reserve).all()
o=(t//D-1)*D
good=(o>=fit0)&np.array([a in A and a-D in A for a in o])
y=z['y'][good].astype(bool); p=z['additive'][good]>z['prior'][good];o=o[good];t=t[good]
train=(o<monitor)&(t<monitor)
test=(o>=monitor)&(t<reserve)
assert np.all(np.diff(o)>0)
print_coverage=dict(train=int(train.sum()),test=int(test.sum()))
if min(train.sum()-900,test.sum()-350)<0:
 print(json.dumps(print_coverage|{'status':'coverage_below_protocol'}));sys.exit(0)
a,b,c=o[test],y[test],p[test]
half=a<1625097600
weights=np.where(y[train],1/y[train].sum(),1/(~y[train]).sum())
rng=np.random.default_rng(20261217)
blocks=[[np.flatnonzero(h&(a//604800==k)) for k in np.unique((a//604800)[h])] for h in (half,~half)]
draws=[np.concatenate([g[i] for g in blocks for i in rng.integers(0,len(g),len(g))]) for _ in range(1000)]
def ba(q,yy):return (q[yy].mean()+(~q[~yy]).mean())/2
def run(key):
 table={}
 for i,w in zip(np.flatnonzero(train),weights):
  k=(key(o[i]),bool(p[i]));n,no,yes=table.get(k,(0,0.,0.));table[k]=(n+1,no+w*(not y[i]),yes+w*y[i])
 q=c.copy()
 for j,i in enumerate(np.flatnonzero(test)):
  n,no,yes=table.get((key(o[i]),bool(p[i])),(0,0.,0.))
  if n>=32 and ((p[i] and no>yes) or (not p[i] and yes>no)):q[j]=not p[i]
 return dict(ba=ba(q,b),repairs=int(((q==b)&(c!=b)).sum()),harms=int(((q!=b)&(c==b)).sum()),halves=[ba(q[h],b[h])-ba(c[h],b[h]) for h in (half,~half)],ci=np.quantile([ba(q[ix],b[ix])-ba(c[ix],b[ix]) for ix in draws if b[ix].any() and (~b[ix]).any()],[.025,.975]).tolist())
print(json.dumps(print_coverage|dict(ref=ba(c,b),primary=run(lambda x:A[x][:3]),no_field=run(lambda x:A[x][:2]),lag=run(lambda x:A[x][:2]+A[x-D][2:3]),median=run(lambda x:A[x][:2]+A[x][3:]))))
