import datetime as dt, json, hashlib
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

D=86400
def utc(s): return int(dt.datetime.fromisoformat(s).replace(tzinfo=dt.timezone.utc).timestamp())
a,b,c,e=map(utc,('2020-10-11','2020-12-31','2021-01-01','2021-12-31'))
ts=np.array(list(range(a,b,D))+list(range(c,e,D)))
fit=ts<b; ev=ts>=c
assert (fit.sum(),ev.sum())==(81,364)
btc={}; hashes={}
def inp(path):
 raw=Path(path).read_bytes(); hashes[str(path)]=hashlib.sha256(raw).hexdigest()
 return json.loads(raw)
for year in (2020,2021):
 data=inp(f'trame-d1-btc-later.6M00oh/{year}.json')['data']
 assert data['pair']=='BTC/USD'
 for r in data['ohlc']:
  t=int(r['timestamp'])+D
  assert t not in btc and t<=utc('2022-01-01')
  btc[t]=float(r['close'])
gold={}
for pair in ('BTCUSDT','PAXGUSDT','PAXGBTC'):
 rows=inp(f'trame-j1-paxg-ratio-extended/{pair}.json')
 assert len(rows)==457
 assert [x[0] for x in rows]==list(range(1000*utc('2020-10-01'),1000*utc('2022-01-01'),1000*D))
 assert all(r[6]+1==r[0]+1000*D for r in rows)
 gold[pair]={(r[6]+1)//1000:float(r[4]) for r in rows}
x0=np.array([[np.log(btc[t-D]/btc[t-(1+w)*D]) for w in (1,7)] for t in ts])
def ret(k,t):
 g=gold[k]; return np.log(g[t]/g[t-D])
synthetic=lambda t:ret('BTCUSDT',t)-ret('PAXGUSDT',t)
direct=lambda t:-ret('PAXGBTC',t)
extra={'ratio':[synthetic(t-D) for t in ts], 'direct':[direct(t-D) for t in ts], 'ratio_delayed':[synthetic(t-8*D) for t in ts]}
y=np.array([btc[t+D]>btc[t] for t in ts])
with np.load('trame-checkpoint-recovery-20261219/daily39/private_predictions.npz',allow_pickle=False) as z:
 h=hashlib.sha256()
 for k in z.files: h.update(k.encode()); h.update(z[k].tobytes())
 assert h.hexdigest()=='9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0'
 zz=np.searchsorted(z['t'],ts+D)
 assert np.array_equal(z['t'][zz],ts+D) and np.array_equal(z['y'][zz],y)
 twin=z['additive'][zz][ev]>z['prior'][zz][ev]
def model(x):
 sc=StandardScaler().fit(x[fit])
 m=LogisticRegression(C=1,solver='lbfgs',max_iter=1000).fit(sc.transform(x[fit]),y[fit])
 return m.predict_proba(sc.transform(x[ev]))[:,1]>.5
base=model(x0)
Y=y[ev]
idx=(np.random.default_rng(20261219).integers(0,len(Y)-13,(2000,26,1))+np.arange(14)).reshape(2000,-1)
assert idx.shape[1]==364
def ba(p,q,axis=None):
 return 50*((p&q).sum(axis=axis)/q.sum(axis=axis)+(~p&~q).sum(axis=axis)/(~q).sum(axis=axis))
def cmp(p,q):
 return [int(((p==Y)&(q!=Y)).sum()),int(((p!=Y)&(q==Y)).sum()),round(float(np.quantile(ba(p[idx],Y[idx],1)-ba(q[idx],Y[idx],1),.05)),5)]
half=ts[ev]<utc('2021-07-01')
def scores(p):
 return [round(float(ba(p[m],Y[m])),5) for m in (np.ones(len(Y),bool),half,~half)]
print(json.dumps({'hashes':hashes,'counts':[int(fit.sum()),int(ev.sum())],'up':int(Y.sum()),'twin':{'ba':scores(twin),'vs_twin':cmp(twin,twin)},'native':{'ba':scores(base),'vs_twin':cmp(base,twin)},
 'alternatives':{k:{'ba':scores(p),'vs_twin':cmp(p,twin),'vs_native':cmp(p,base)} for k,v in extra.items() for p in [model(np.c_[x0,v])]}},sort_keys=True))
