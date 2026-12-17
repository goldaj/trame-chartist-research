import numpy as np,pandas as pd,hashlib,sys,json
from pathlib import Path
root=Path(sys.argv[1]); H=3600; split=1609459200; cutoff=1640995200
def digest(f): return hashlib.sha256(f.read_bytes()).hexdigest()
f=root/'exotic115/private_predictions.npz'
assert digest(f)=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
z=np.load(f); t=z['t']; assert (t<cutoff).all()
A={}; hashes={}
def ratio(a,b):return float(a/b) if b else 0.
for year in (2020,2021):
 f=root/f'input/BTCUSD_bitstamp_1min_{year}.csv.gz';hashes[year]=digest(f)
 q=pd.read_csv(f,usecols=['datetime_utc','open','close'])
 ts=pd.to_datetime(q['datetime_utc'],utc=True).astype('int64').to_numpy()//10**9
 assert (ts%60==0).all() and (np.diff(ts)>0).all() and (ts<cutoff).all()
 pp=q.open.to_numpy();cc=q.close.to_numpy()
 for i in np.flatnonzero(ts%H==0):
  if i+59>=len(ts) or ts[i+59]-ts[i]!=3540:continue
  x=np.r_[pp[i],cc[i:i+60]]
  if not np.all(np.isfinite(x)) or np.any(x<=0):continue
  d=np.diff(np.log(x)).reshape(12,5)
  pulses=d.sum(axis=1); j=int(np.abs(pulses).argmax())
  A[ts[i]+H]=(int(np.sign(pulses.sum())),int(np.sign(pulses[j])),j//4)
o=t-H
sel=np.isin(o,list(A)) & (o>=1577836800) & ((t<split)|(o>=split))
o=o[sel];y=z['y'][sel].astype(bool);p=(z['cut']>z['prior'])[sel]
assert (np.diff(o)>0).all()
X=np.array([A[i] for i in o]);train=o<split;test=~train;ot=o[test];yt=y[test];pt=p[test]
assert train.any() and test.any()

weights=np.where(y[train],1/y[train].sum(),1/(~y[train]).sum())
half=ot<1625097600
def ba(q,a):return float((q[a].mean()+(~q[~a]).mean())/2)
def run(keys):
 g={}
 for i,w in zip(np.flatnonzero(train),weights):
  k=keys[i],bool(p[i]);n,no,yes=g.get(k,(0,0.,0.))
  g[k]=(n+1,no+w*(not y[i]),yes+w*y[i])
 q=pt.copy()
 for j,i in enumerate(np.flatnonzero(test)):
  n,no,yes=g.get((keys[i],bool(p[i])),(0,0.,0.))
  if n>=32 and ((p[i] and no>yes) or (not p[i] and yes>no)):q[j]=not p[i]
 return q
rng=np.random.default_rng(20261217)
blocks=[[np.flatnonzero(h&(ot//604800==j)) for j in np.unique((ot//604800)[h])] for h in (half,~half)]
draws=[]
for _ in range(1000):
 ii=np.concatenate([g[j] for g in blocks for j in rng.integers(0,len(g),len(g))])
 if yt[ii].any() and (~yt[ii]).any():draws.append(ii)
def summ(q):
 return dict(ba=ba(q,yt),delta=ba(q,yt)-ba(pt,yt),repairs=int(((q==yt)&(pt!=yt)).sum()),harms=int(((q!=yt)&(pt==yt)).sum()),
             halves=[ba(q[h],yt[h])-ba(pt[h],yt[h]) for h in (half,~half)],
             ci=np.quantile([ba(q[ii],yt[ii])-ba(pt[ii],yt[ii]) for ii in draws],[.025,.975]).tolist())
clock=pd.to_datetime(o,unit='s',utc=True)
active={'london':clock.tz_convert('Europe/London').hour==17,'fixed16':clock.hour==16,'fixed17':clock.hour==17}
result={}
for name,mask in active.items():
 q=run(mask.tolist());q[~mask[test]]=pt[~mask[test]]
 result[name]=dict(active_train=int(mask[train].sum()),active_monitor=int(mask[test].sum()),**summ(q))
print(json.dumps(dict(train=int(train.sum()),monitor=int(test.sum()),base=ba(pt,yt),hashes=hashes,arms=result),indent=2))
