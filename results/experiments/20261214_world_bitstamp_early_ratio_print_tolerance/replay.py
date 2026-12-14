import sys,gzip,csv,datetime as dt,json,hashlib
from pathlib import Path
from decimal import Decimal
import numpy as np
PINS={"ethusd-2018.json":"2aa1f38e2566710a5e97f59df331fd7b1f00d55f59c422cc933b274abe3261e4","ethusd-2019.json":"f4ada6dd9ca7b847d8b04ce91bb732572aef10b8bd14974fd3264ca7622488f2","ethbtc-ohlc-2018.json":"7c12a0cdb2455d8168cfa8f5544184b4fe3d09af573877a978c94fec3a4781a5","ethbtc-ohlc-2019.json":"6e392075683f2a11ccec009f9cf3c7a823dbb30927ed24dc75e11b8f25f9b01a","BTCUSD_bitstamp_1min_2018.csv.gz":"5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822","BTCUSD_bitstamp_1min_2019.csv.gz":"0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c"}
def check(f):
 h=hashlib.sha256(f.read_bytes()).hexdigest()
 assert h==PINS[f.name]

from fractions import Fraction
def band(s):
 d=Decimal(s);p=Fraction(d);r=Fraction(Decimal(1).scaleb(d.as_tuple().exponent))/2
 assert p>r
 return p-r,p+r,p
def div(a,b):return (a[0]/b[1],a[1]/b[0],a[2]/b[2])
def dataset(path,y,pair):
 check(path);q=json.loads(path.read_bytes())['data'];assert q['pair']==pair
 out={}
 for r in q['ohlc']:
  o=int(r['timestamp']);d=dt.datetime.fromtimestamp(o,dt.timezone.utc)
  assert d.year==y and o%86400==0 and o not in out
  out[o]=band(r['open']),band(r['close'])
 return out
out={}
roots=list(map(Path,sys.argv[1:4]))
for y in [2018,2019]:
 e=dataset(roots[0]/f'ethusd-{y}.json',y,'ETH/USD');n=dataset(roots[1]/f'ethbtc-ohlc-{y}.json',y,'ETH/BTC')
 f=roots[2]/f'BTCUSD_bitstamp_1min_{y}.csv.gz';check(f);m={}
 with gzip.open(f,'rt') as z:
  for r in csv.DictReader(z):
   t=int(dt.datetime.fromisoformat(r['datetime_utc']).timestamp());assert t%60==0 and t not in m
   m[t]=r['open'],r['close']
 k0=sorted(e.keys()&n.keys())
 count=dict(n=0,nominal_opposition=0,certain_opposition=0,open_bands_disjoint=0,close_bands_disjoint=0,return_bands_disjoint=0)
 def sgn(x):return int(x>1)-int(x<1)
 def cert(a):
  if a[0]>1:return 1
  if a[1]<1:return -1
  return 0
 def disjoint(a,b):return a[1]<b[0] or b[1]<a[0]
 for k in k0:
  if any(u not in m for u in range(k,k+86400,60)):continue
  X,Y=div(e[k][0],band(m[k][0])),div(e[k][1],band(m[k+86340][1]))
  U,V=n[k]
  a,b=div(V,U),div(Y,X)
  count['n']+=1
  count['nominal_opposition']+=sgn(a[2])*sgn(b[2])<0
  count['certain_opposition']+=cert(a)*cert(b)<0
  count['open_bands_disjoint']+=disjoint(X,U)
  count['close_bands_disjoint']+=disjoint(Y,V)
  count['return_bands_disjoint']+=disjoint(a,b)
 out[y]=count
print(json.dumps(dict(metrics=out,pins=PINS)))
