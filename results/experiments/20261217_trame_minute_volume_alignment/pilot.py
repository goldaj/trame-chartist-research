"""Minute volume alignment pilot, See PROTOCOL.md."""
import gzip, hashlib, json, sys, itertools
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

root=Path(sys.argv[1])
def stamp(s): return int(np.datetime64(s,'s').astype(int))
Y17,Y20,Y21,Y22=map(stamp,('2017-01-01','2020-01-01','2021-01-01','2022-01-01'))
fp=root/'exotic115/private_predictions.npz'
assert hashlib.sha256(fp.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
z=np.load(fp)
first=Y17; N=(Y22-first)//60
sign=np.full(N,np.nan); vol=np.full(N,np.nan)
digests={}
for year in range(2017,2022):
 p=root/'input'/f'BTCUSD_bitstamp_1min_{year}.csv.gz'
 digests[str(year)]=hashlib.sha256(p.read_bytes()).hexdigest()
 d=pd.read_csv(p,usecols=['datetime_utc','open','close','volume'])
 t=pd.to_datetime(d.datetime_utc,utc=True).astype('int64').to_numpy()//10**9
 assert (t%60==0).all() and (np.diff(t)>0).all()
 assert t.min()>=stamp(f'{year}-01-01') and t.max()<stamp(f'{year+1}-01-01')
 ix=(t-first)//60; vv=d.volume.to_numpy(); oo=d.open.to_numpy(); cc=d.close.to_numpy()
 good=np.isfinite(vv)&np.isfinite(oo)&np.isfinite(cc)&(vv>=0)&(oo>0)&(cc>0)
 sign[ix[good]]=np.sign(cc[good]-oo[good]); vol[ix[good]]=vv[good]
with gzip.open(root/'input/BTCUSD_bitstamp_hourly_2012-2026.csv.gz','rt') as f:
 prefix=[next(f), *itertools.takewhile(lambda line:line[:4]<'2022',f)]
import io
h=pd.read_csv(io.StringIO(''.join(prefix)))
ht=pd.to_datetime(h.datetime_utc,utc=True).astype('int64').to_numpy()//10**9
assert (np.diff(ht)>0).all() and len(ht)==len(set(ht))
cl=dict(zip(ht,h.close))
i=np.flatnonzero((z['t']>=Y17+7200)&(z['t']<Y22))
t=z['t'][i]
r=((t-7200-first)//60)[:,None]+np.arange(60)
ss=sign[r]; vv=vol[r]
c0=np.array([cl.get(a-7200,np.nan) for a in t]); c1=np.array([cl.get(a-3600,np.nan) for a in t])
ok=np.isfinite(ss+vv).all(axis=1)&(vv.sum(axis=1)>0)&np.isfinite(c0+c1)&(c0!=c1)
i,t,ss,vv,c0,c1=(a[ok] for a in (i,t,ss,vv,c0,c1))
y=z['y'][i]; assert np.array_equal(c1>c0,y)
m0=z['cut'][i]-z['prior'][i];m1=z['min15'][i]-z['prior'][i]
a=m0>0;b=m1>0;dis=a!=b
tr=t<Y20;te=~tr
margin=np.c_[abs(m0),abs(m1),a]
shape=np.c_[margin,ss.reshape(-1,12,5).mean(-1)]
def weighted(v):
 return (ss*v).reshape(-1,12,5).sum(-1)/v.sum(1)[:,None]
arms={'CUT':a[te]}
for k,x in [('margin',margin),('shape',shape),('aligned', np.c_[shape,weighted(vv)]),
            ('rotated',np.c_[shape,weighted(np.roll(vv,30,axis=1))])]:
 take=tr&dis;sc=StandardScaler().fit(x[take])
 mod=LogisticRegression(C=1,max_iter=500).fit(sc.transform(x[take]),(b==y)[take])
 q=a[te].copy()
 q[dis[te]]=np.where(mod.predict_proba(sc.transform(x[te&dis]))[:,1]>.5,b[te&dis],a[te&dis])
 arms[k]=q
y=y[te];tm=t[te]; ys=[tm<Y21,tm>=Y21]
def ba(p,y):return float((p[y].mean()+(~p[~y]).mean())/2)
bins=[[np.flatnonzero(h&(tm//604800==w)) for w in np.unique(tm[h]//604800)] for h in ys]
rng=np.random.default_rng(20261217)
boot=[np.concatenate([g[w] for g in bins for w in rng.integers(len(g),size=len(g))]) for _ in range(2000)]
def contrast(a,b):
 return dict(pooled=100*(ba(a,y)-ba(b,y)), years=[100*(ba(a[h],y[h])-ba(b[h],y[h])) for h in ys],
 ci=np.quantile([100*(ba(a[j],y[j])-ba(b[j],y[j])) for j in boot],[.025,.975]).tolist())
base=arms['CUT']
print(json.dumps(dict(minute_sha256=digests,hourly_consumed_prefix_sha256=hashlib.sha256(''.join(prefix).encode()).hexdigest(),
 train=int(tr.sum()),train_disagree=int((tr&dis).sum()),monitor=int(te.sum()),monitor_disagree=int((te&dis).sum()),
 by_year=[int(h.sum()) for h in ys], arms={k:dict(BA=100*ba(q,y),year_BA=[100*ba(q[h],y[h]) for h in ys],
 repairs=int(((q==y)&(base!=y)).sum()),harms=int(((q!=y)&(base==y)).sum()),versus_CUT=contrast(q,base)) for k,q in arms.items()},
 aligned_vs_shape=contrast(arms['aligned'],arms['shape']),aligned_vs_rotated=contrast(arms['aligned'],arms['rotated'])),indent=2))
