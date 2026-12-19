from decimal import Decimal as D
from collections import Counter
import hashlib,json,numpy as np
from pathlib import Path
H=3600
B={}; sha={}
for p in sorted(Path('.').glob('trame-btc-h1-2018*/hourly/2018-*.json'))+sorted(Path('trame-h1-native-four.jhYL0J').glob('2019-*.json')):
 raw=p.read_bytes()
 sha[p.stem]=hashlib.sha256(raw).hexdigest()
 x=json.loads(raw)['data']; assert x['pair']=='BTC/USD'
 for r in x['ohlc']:
  t=int(r['timestamp'])+H;c,v=D(r['close']),D(r['volume'])
  assert t%H==0 and t not in B and c.is_finite() and v.is_finite() and c>0 and v>=0
  B[t]=(c,v)
st=[int(np.datetime64(d,'s').astype(int)) for d in ('2018-01-01','2019-01-01','2020-01-01')]
buckets={}
for i in range(2):
 S=[t for t in sorted(B) if st[i]+H<=t<st[i+1] and t-H in B and t-H>st[i]]
 y=np.array([B[t][0]>B[t-H][0] for t in S]);flat=np.array([B[t][0]==B[t-H][0] for t in S])
 v0=np.array([min(B[t][1],B[t-H][1])==0 for t in S])
 buckets[str(2018+i)]=dict(n=len(S),up=int(y.sum()),down=int((~(y|flat)).sum()),flat=int(flat.sum()),flat_any_zero_volume=int((flat&v0).sum()))
p=Path('trame-checkpoint-recovery-20261219/exotic115/private_predictions.npz')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
with np.load(p,allow_pickle=False) as z:
 ts=z['t']
 for i in range(2):
  ix=[j for j,t in enumerate(ts) if st[i]+H<=t<st[i+1] and t in B and t-H in B and t-H>st[i]]
  t=ts[ix]; yy=z['y'][ix]
  assert np.array_equal(yy,[B[t][0]>B[t-H][0] for t in t])
  buckets[str(2018+i)]['matched']=len(t)
  if i==1:
   pred=z['cut'][ix]>z['prior'][ix]
   flat=np.array([B[t][0]==B[t-H][0] for t in t])
   down=~yy
   repair=(pred&flat).sum()
   ba=50*(pred[yy].mean()+(~pred[down]).mean())
   delta=50*repair/down.sum()
   buckets[str(2018+i)].update(cut_balanced=float(ba),flat_matched=int(flat.sum()),fp_total=int((pred&down).sum()),flat_fp=int(repair),flat_only_oracle_ba=float(ba+delta),flat_only_oracle_gain_pp=float(delta))
print(json.dumps(dict(buckets=buckets,sha256=sha),sort_keys=True))
