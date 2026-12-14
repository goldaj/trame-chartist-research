from pathlib import Path
import csv,gzip,sys,json,datetime as dt,hashlib
from decimal import Decimal
def pin(p,h):
 v=Path(p).read_bytes();assert hashlib.sha256(v).hexdigest()==h
 return v
eth={}
for f,h in zip(sys.argv[1:3],['0bb2685f9f04e560914e14e01e338d6ed60eea9e43a282aa2960774e0b96a0f5','4f78b86e89ba71e93a793dcaf4df18b077f6f8d6c70090fc17c78e418d3a78ec']):
 for v in json.loads(pin(f,h)):
  a,cl=int(v[0]),int(v[6]); assert a%3600000==0 and cl-a==3599999 and a//1000 not in eth
  eth[a//1000]=int(Decimal(v[4]).compare(Decimal(v[1])))
s,e=min(eth),max(eth)+3600
assert list(sorted(eth))==list(range(s,e,3600)) and len(eth)==120
pin(sys.argv[3],'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c')
minu={}
with gzip.open(sys.argv[3],'rt') as f:
 for r in csv.DictReader(f):
  tm=int(dt.datetime.fromisoformat(r['datetime_utc']).timestamp())
  if not s-3600<=tm<e+3600:continue
  assert tm%60==0 and tm not in minu
  v=[Decimal(r[k]) for k in ('open','high','low','close')]
  assert 0<v[2]<=min(v[0],v[3])<=max(v[0],v[3])<=v[1]
  minu[tm]=v
btc={}
for tm in range(s-3600,e+3600,3600):
 k=range(tm,tm+3600,60)
 if any(z not in minu for z in k):continue
 btc[tm]=int(minu[tm+3540][3].compare(minu[tm][0]))
def cmp(shift):
 z=[(v,btc[t+shift*3600]) for t,v in eth.items() if t+shift*3600 in btc]
 return dict(n=len(z),strict_same=sum(a*b>0 for a,b in z),strict_opposite=sum(a*b<0 for a,b in z),ties=sum(not a*b for a,b in z))
# q is the UTC forecast origin. Forecast must still be in document range.
support=[q for q in range(s,e,3600) if all(k in eth and k in btc for k in range(q-25*3600,q-3600,3600))]
print(json.dumps(dict(btc_minutes=len(minu),eth_hours=len(eth),windows=len(support),same={i:cmp(i) for i in [-1,0,1]})))
