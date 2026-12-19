import hashlib,json
from collections import Counter
from decimal import Decimal as D
from datetime import datetime,timezone
from pathlib import Path
import numpy as np
S=86400
def t(y):return int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
B={}; hashes={}; count={}
for y in range(2013,2022):
 root=next(p for lo,hi,p in [(2013,2014,'trame-btc-d1-2013-14'),(2015,2016,'trame-btc-d1-2015-16'),(2017,2019,'trame-j1-bitstamp-source.EogYfw'),(2020,2021,'trame-d1-btc-later.6M00oh')] if lo<=y<=hi)
 p=Path(root)/f'{y}.json'
 raw=p.read_bytes()
 hashes[y]=hashlib.sha256(raw).hexdigest()
 x=json.loads(raw)['data']; assert x['pair']=='BTC/USD'
 assert [int(r['timestamp']) for r in x['ohlc']]==list(range(t(y),t(y+1),S))
 for r in x['ohlc']:
  o,h,l,c,v=[D(r[k]) for k in ('open','high','low','close','volume')]
  assert all(q.is_finite() for q in (o,h,l,c,v)) and 0<l<=min(o,c)<=max(o,c)<=h and v>=0
  B[int(r['timestamp'])]=(c,v)
 C=Counter(n=0,up=0,down=0,ties=0,ties_zero_volume=0,zero_volume_pairs=0)
 for d in range(t(y),t(y+1),S):
  if d-S not in B: continue
  a,v=B[d-S]; b,w=B[d]
  flat=(a==b); zero=min(v,w)==0
  C['n']+=1; C['up']+=b>a;C['down']+=b<a;C['ties']+=flat
  C['ties_zero_volume']+=flat and zero;C['zero_volume_pairs']+=zero
 count[y]=C
with np.load('trame-checkpoint-recovery-20261219/daily39/private_predictions.npz',allow_pickle=False) as z:
 h=hashlib.sha256()
 for k in z.files:h.update(k.encode());h.update(z[k].tobytes())
 assert h.hexdigest()=='9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0'
 tt=z['t']; assert tt.min()>=t(2017) and tt.max()<t(2022)
 y=np.array([B[d-S][0]>B[d-2*S][0] for d in tt])
 assert np.array_equal(y,z['y'])
print(json.dumps(dict(count=count,bank_exact=len(y),sha=hashes),sort_keys=True))
