import sys,gzip,csv,datetime as dt,json,hashlib
from pathlib import Path
from decimal import Decimal
import numpy as np
PINS={"ethusd-2018.json":"2aa1f38e2566710a5e97f59df331fd7b1f00d55f59c422cc933b274abe3261e4","ethusd-2019.json":"f4ada6dd9ca7b847d8b04ce91bb732572aef10b8bd14974fd3264ca7622488f2","ethbtc-ohlc-2018.json":"7c12a0cdb2455d8168cfa8f5544184b4fe3d09af573877a978c94fec3a4781a5","ethbtc-ohlc-2019.json":"6e392075683f2a11ccec009f9cf3c7a823dbb30927ed24dc75e11b8f25f9b01a","BTCUSD_bitstamp_1min_2018.csv.gz":"5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822","BTCUSD_bitstamp_1min_2019.csv.gz":"0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c"}
def check(f):
 h=hashlib.sha256(f.read_bytes()).hexdigest()
 assert h==PINS[f.name]
def dataset(path,y,pair):
 check(path)
 q=json.loads(path.read_bytes())['data'];assert q['pair']==pair
 out={}
 for r in q['ohlc']:
  o=int(r['timestamp']);d=dt.datetime.fromtimestamp(o,dt.timezone.utc)
  assert d.year==y and o%86400==0 and o not in out
  a,h,l,b=[Decimal(r[k]) for k in ('open','high','low','close')]
  assert 0<l<=min(a,b)<=max(a,b)<=h
  v=float(r['volume']);assert np.isfinite(v) and v>=0
  out[o]=(np.log([float(a),float(b)]),v)
 return out
PINS.update({"ethusd-2020.json":"08e90be96bc438f634979f93f6276078189d080108ab60b11a75519d65cb7014","ethusd-2021.json":"7fd57a7236dda65f3d269c718cccd1158f97e48cf2b05efa5468e3c4aa77460c","ethbtc-ohlc-2020.json":"19e6281284fb3ed6473440e18a028c181f3fde741e86b1ab7f6c9be39ba31082","ethbtc-ohlc-2021.json":"800e6bde1192e037401775cfdc09b8d24a7a561670fcbdc6cfbab9c9c2642a79","BTCUSD_bitstamp_1min_2020.csv.gz":"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532","BTCUSD_bitstamp_1min_2021.csv.gz":"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"})


from bisect import bisect_right
roots=list(map(Path,sys.argv[1:3]))
raw={}
for y in [2018,2019,2020,2021]:
 e=dataset(roots[0]/f'ethusd-{y}.json',y,'ETH/USD')
 n=dataset(roots[1]/f'ethbtc-ohlc-{y}.json',y,'ETH/BTC')
 assert len(e)==len(n)==(366 if y==2020 else 365)
 for d in e.keys()&n.keys():raw[d]=[e[d][1],n[d][1]]
train=list(zip(*[q for k,q in sorted(raw.items()) if k<1577836800]))
train=[sorted(q) for q in train];assert len(train[0])==730
def cdf(q,v):return bisect_right(q,v)/len(q)
out={}
for K,v in sorted(raw.items()):
 d=dt.datetime.fromtimestamp(K,dt.timezone.utc)
 if not all(k in raw for k in range(K-28*86400,K,86400)):continue
 hist=list(zip(*[raw[k] for k in range(K-28*86400,K,86400)]));hist=list(map(sorted,hist))
 r=[cdf(x,y) for x,y in zip(train,v)];s=[cdf(x,y) for x,y in zip(hist,v)]
 sat=[z>q[-1] for z,q in zip(v,train)]
 for key in [str(d.year),str(d.year)+('-weekend' if d.weekday()>=5 else '-week')]:
  out.setdefault(key,[]).append(r+s+sat)
def stats(x):
 a=np.array(x);return dict(n=len(a),medians=np.median(a[:,:4],axis=0).tolist(),fixed_native_above=float((a[:,1]>a[:,0]).mean()),local_native_above=float((a[:,3]>a[:,2]).mean()),above_warm_max=np.sum(a[:,4:],axis=0).astype(int).tolist())
print(json.dumps(dict(metrics={k:stats(x) for k,x in out.items()},pins=PINS)))
