import hashlib,json
from decimal import Decimal as D
from pathlib import Path
from collections import Counter
import sys
a=1538352000;b=a+172800
def read(p,step):
 raw=Path(p).read_bytes()
 rows=json.loads(raw,parse_float=D)
 S={}
 for row in rows:
  t,o,c,h,l,v=row
  assert t%1000==0
  t//=1000
  assert a<=t<b and t%step==0 and t not in S
  assert 0<l<=min(o,c)<=max(o,c)<=h and v>=0
  S[t]=(D(o),D(h),D(l),D(c),D(v))
 assert S and sorted(S)==list(S)
 return S,hashlib.sha256(raw).hexdigest()
M,m=read('1m.json',60); H,h=read('1h.json',3600)
x=json.loads(Path(sys.argv[1]).read_bytes())['data']
assert x['pair']=='BTC/USD'
T={int(r['timestamp']):D(r['close']) for r in x['ohlc']}
I=Counter()
for t in range(a,b,3600):
 r=[M[k] for k in range(t,t+3600,60) if k in M]
 I['complete_grid_hours']+=len(r)==60
 if not r or t not in H:continue
 native=H[t]
 I['hour_aggregate_paired']+=1
 I['high_mismatch']+=max(x[1] for x in r)!=native[1]
 I['low_mismatch']+=min(x[2] for x in r)!=native[2]
 I['close_mismatch']+=r[-1][3]!=native[3]
 I['volume_mismatch']+=abs(sum(x[4] for x in r)-native[4])>D('0.00001')
 if t>=a+3600 and t-3600 in H:
  I['signs_paired']+=1
  I['sign_mismatch']+=(H[t][3]>H[t-3600][3])!=(T[t]>T[t-3600])
print(json.dumps(dict(minutes=len(M),hours=len(H),sha256=[m,h],counts=I),sort_keys=True))
