import hashlib,json,sys
from decimal import Decimal
from pathlib import Path
r=Path(sys.argv[1])
s=1539561600
def read(p,expected):
    raw=p.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==expected
    d=json.loads(raw)["data"]
    assert d['pair'].upper().replace('/','')=='BTCUSD'
    rows=d['ohlc']
    out={int(x['timestamp']):tuple(Decimal(x[k]) for k in ("open","high","low","close","volume")) for x in rows}
    assert len(out)==len(rows)
    return out
m=read(r/'m1-20181015/60.json','d72069bc238d8983b47c4bc216203375b82bab52e66c6633fb75c66607aa6b9e')
h=read(r/'m1-20181015/3600.json','3f9867341e9f5d26d95e4f9673ecf8934aed04eada81b1dcceb350111ac80321')
a=read(r/'trame-btc-h1-2018q4/hourly/2018-10.json','afe267689c5e5fe8dc683054a181439ffa6fb6730b26336bd9a3d48b5ed8d025')
starts=range(s,s+28800,3600)
assert sorted(h)==list(starts) and sorted(m)==list(range(s,s+28800,60))
hourly_same=sum(h[t]==a[t] for t in starts)
closes_same=sum(m[t+3540][3]==a[t][3] for t in starts)
def sign(x):return (x>0)-(x<0)
actual=[sign(m[t+3540][3]-m[t-60][3]) for t in list(starts)[1:]]
reference=[sign(a[t][3]-a[t-3600][3]) for t in list(starts)[1:]]
print(json.dumps(dict(hourly_same=hourly_same,closes_same=closes_same,
    direction_same=sum(x==y for x,y in zip(actual,reference)),direction_total=7,
    witness_lag_same=sum(x==y for x,y in zip(actual[1:],reference[:-1])),witness_lag_total=6),sort_keys=True))
