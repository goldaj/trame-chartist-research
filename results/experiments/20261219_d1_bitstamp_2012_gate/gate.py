from datetime import datetime,timezone
from decimal import Decimal as D
from pathlib import Path
import json,hashlib,sys
def dt(s):return int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
def iso(t):return datetime.fromtimestamp(t,timezone.utc).date().isoformat()
step=86400
def load(p,a,b):
 raw=Path(p).read_bytes()
 v=json.loads(raw)['data']; assert v['pair']=='BTC/USD'
 bars={}
 for x in v['ohlc']:
  t=int(x['timestamp'])
  assert a<=t<b and t%step==0 and t not in bars
  o,h,l,c,n=[D(x[k]) for k in ('open','high','low','close','volume')]
  assert all(v.is_finite() for v in (o,h,l,c,n)) and 0<l<=min(o,c)<=max(o,c)<=h and n>=0
  bars[t]=(c,n)
 assert list(bars)==sorted(bars)
 return bars,hashlib.sha256(raw).hexdigest()
a,b,c=map(dt,('2012-01-01','2013-01-01','2014-01-01'))
m,h=load(sys.argv[1],a,b)
bridge,j=load(sys.argv[2],b,c)
expected=set(range(a,b,step))
dates=sorted(m)
print(json.dumps(dict(count=len(m),missing=len(expected-set(m)),first=iso(dates[0]) if dates else None,last=iso(dates[-1]) if dates else None,
zero_volume=sum(n==0 for p,n in m.values()),qualified=set(m)==expected,sha_2012=h,sha_2013=j,bridge_contiguous=b-step in m and b in bridge,
contiguous_daily_label_pairs=sum(t-step in m for t in m)),sort_keys=True))
