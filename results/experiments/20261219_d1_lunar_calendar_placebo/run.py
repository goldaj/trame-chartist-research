from pathlib import Path
from decimal import Decimal as D
import hashlib,json,numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

d=86400
def utc(s):return int(np.datetime64(s,'s').astype(int))
a,b,c=[utc(j) for j in ('2017-01-01','2020-01-01','2022-01-01')]
B={}; sha={}
for year in range(2017,2022):
 p=Path('trame-j1-bitstamp-source.EogYfw' if year<=2019 else 'trame-d1-btc-later.6M00oh')/f'{year}.json'
 raw=p.read_bytes();sha[year]=hashlib.sha256(raw).hexdigest()
 x=json.loads(raw)['data']; assert x['pair']=='BTC/USD'
 assert [int(r['timestamp']) for r in x['ohlc']]==list(range(utc(f'{year}-01-01'),utc(f'{year+1}-01-01'),d))
 for r in x['ohlc']:
  o,h,l,z=[D(r[k]) for k in ('open','high','low','close')]
  assert 0<l<=min(o,z)<=max(o,z)<=h
  B[int(r['timestamp'])+d]=(h,l,z)
with np.load('trame-checkpoint-recovery-20261219/daily39/private_predictions.npz',allow_pickle=False) as z:
 q=hashlib.sha256()
 for k in z.files:q.update(k.encode());q.update(z[k].tobytes())
 assert q.hexdigest()=='9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0'
 ts=z['t']; mask=(ts>=a+10*d)&(ts<c)&(ts!=b-d)
 ts=ts[mask]; yy=z['y'][mask]; ref=z['additive'][mask]>z['prior'][mask]
 assert np.array_equal(yy,[B[t][2]>B[t-d][2] for t in ts])
tr=ts<b; e=ts>=b; y=yy[e]; twin=ref[e]; assert len(y)==731
origin=ts-d
def native(t):
 h,l,z=B[t-d]
 return [np.log(float(z/B[t-2*d][2])),np.log(float(z/B[t-8*d][2])),np.log(float(h/l)),
         np.sin(2*np.pi*(t//d%7)/7),np.cos(2*np.pi*(t//d%7)/7)]
X=np.array([native(t) for t in origin])
days=(origin-utc('2000-01-06T18:14:00'))/d
phi=2*np.pi*days/29.53059
def f(X):
 sc=StandardScaler().fit(X[tr])
 m=LogisticRegression(C=1,solver='lbfgs',max_iter=1000).fit(sc.transform(X[tr]),yy[tr])
 return m.predict_proba(sc.transform(X[e]))[:,1]>.5
p={k:f(x) for k,x in {'native':X,'phase0':np.c_[X,np.cos(phi)],'phase90':np.c_[X,np.cos(phi+np.pi/2)],'phase180':np.c_[X,np.cos(phi+np.pi)],'phase270':np.c_[X,np.cos(phi+3*np.pi/2)],'period30':np.c_[X,np.cos(2*np.pi*days/30)]}.items()}
assert np.array_equal(p['phase0'],p['phase180']) and np.array_equal(p['phase90'],p['phase270'])
w=(ts[e]-ts[e][0])//(7*d); K=int(w.max())+1
idx=np.random.default_rng(20261219).integers(0,K,(2000,K))
def ba(q,y):return float(50*(q[y].mean()+(~q[~y]).mean()))
def pair(q,b):
 u=q.astype(int)-b.astype(int)
 pos,neg,gp,gn=np.array([np.bincount(w,weights=x,minlength=K) for x in (y,~y,u*y,-u*~y)])[:,idx].sum(2)
 assert min(pos.min(),neg.min())>0
 return [int(((q==y)&(b!=y)).sum()),int(((q!=y)&(b==y)).sum()),round(float(np.quantile(50*(gp/pos+gn/neg),.05)),5)]
print(json.dumps(dict(fit=int(tr.sum()),eval=len(y),sha=sha,twin=ba(twin,y),models={k:dict(ba=ba(q,y),vs_native=pair(q,p['native']),vs_twin=pair(q,twin)) for k,q in p.items()}),sort_keys=True))
