import hashlib, json
from decimal import Decimal as D
from pathlib import Path
import sys
S=1539561600
root=Path(sys.argv[1])
def read(step,n):
    raw=(root/f'{step}.json').read_bytes()
    obj=json.loads(raw)['data']
    assert obj['pair'].upper().replace('/','')=='BTCUSD'
    rows=obj['ohlc']
    assert [int(r['timestamp']) for r in rows]==[S+i*step for i in range(n)]
    vals=[tuple(D(r[k]) for k in ('open','high','low','close','volume')) for r in rows]
    assert all(l<=min(o,c)<=max(o,c)<=h and v>=0 for o,h,l,c,v in vals)
    return rows,vals,hashlib.sha256(raw).hexdigest()
raw,m,msha=read(60,480)
_,h,hsha=read(3600,8)
keys=['first_open','trade_open','high','low','close','volume','last_close_false_open']
n=dict.fromkeys(keys,0)
expected_close=[]
for i,H in enumerate(h):
    rows=m[i*60:(i+1)*60]
    vals=(rows[0][0], next((r[0] for r in rows if r[4]>0),None),
          max(r[1] for r in rows),min(r[2] for r in rows),rows[-1][3],
          sum(r[4] for r in rows),rows[-1][3])
    expected_close.append(vals[4])
    for key,v,target in zip(keys,vals,(H[0],H[0],*H[1:],H[0])):
        n[key]+=int(v==target)
bad=raw[:11]+raw[12:]
gap_rejected=[int(r['timestamp']) for r in bad]!=[S+i*60 for i in range(480)]
def sign(x):return (x>0)-(x<0)
directions=sum(sign(expected_close[i]-expected_close[i-1])==sign(h[i][3]-h[i-1][3]) for i in range(1,8))
print(json.dumps(dict(minutes=len(m),hours=len(h),counts=n,directions=directions,
                      gap_rejected=gap_rejected,sha256_minute=msha,sha256_hour=hsha),sort_keys=True))
