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
  out[o]=np.log([float(a),float(b)])
 return out
out={}
roots=list(map(Path,sys.argv[1:4]))
for y in [2018,2019]:
 e=dataset(roots[0]/f'ethusd-{y}.json',y,'ETH/USD')
 n=dataset(roots[1]/f'ethbtc-ohlc-{y}.json',y,'ETH/BTC')
 f=roots[2]/f'BTCUSD_bitstamp_1min_{y}.csv.gz';check(f);m={}
 with gzip.open(f,'rt') as z:
  for r in csv.DictReader(z):
   t=int(dt.datetime.fromisoformat(r['datetime_utc']).timestamp());assert t%60==0 and t not in m
   m[t]=float(r['open']),float(r['close'])
 d={}
 for k in sorted(e.keys()&n.keys()):
  if all(u in m for u in range(k,k+86400,60)):
   d[k]=np.log([m[k][0],m[k+86340][1]])
 t=sorted(d);A=np.array([n[k] for k in t])*10000;B=np.array([e[k]-d[k] for k in t])*10000
 a=np.diff(A,axis=1).ravel();b=np.diff(B,axis=1).ravel();z=a-b
 mat={}
 for eps in [1e-10,1,5]:
  P=np.where(abs(a)>eps,np.sign(a),0);Q=np.where(abs(b)>eps,np.sign(b),0)
  mat[str(eps)]=dict(opposite=int((P*Q<0).sum()),one_neutral=int(((P==0)^(Q==0)).sum()),strict_same=int((P*Q>0).sum()),both_neutral=int(((P==0)&(Q==0)).sum()))
 out[y]=dict(ethusd=len(e),ethbtc=len(n),both=len(e.keys()&n.keys()),common=len(t),two_adjacent=sum((k-86400) in d for k in t),variance_bp=float(np.var(z)),residual=np.quantile(abs(z),[.5,.9,.95,.99]).tolist(),cases=mat)
print(json.dumps(dict(metrics=out,pins=PINS)))
