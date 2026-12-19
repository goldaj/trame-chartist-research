"""Usage: python check.py public_quotes_btcusd_20190601.csv.gz"""
import csv
import gzip
import sys
from bisect import bisect_left
from datetime import datetime, timezone

BASE = int(datetime(2019, 6, 1, tzinfo=timezone.utc).timestamp() * 10**6)
HOUR = 3600 * 10**6
with gzip.open(sys.argv[1], "rt") as f:
    rows = list(csv.DictReader(f))

def fields(r):
    return (
        int(r["timestamp"]), int(r["local_timestamp"]),
        float(r["bid_price"]), float(r["ask_price"]),
        float(r["bid_amount"]), float(r["ask_amount"]),
    )

a = [fields(r) for r in rows]
bad = sum(not (0 < b <= c and d >= 0 and e >= 0) for t,l,b,c,d,e in a)
meta = {(r["exchange"], r["symbol"]) for r in rows}
assert meta == {("bitstamp", "BTCUSD")}
neg = sum(l < t for t,l,*_ in a)
td = sum(not (BASE <= t < BASE + 24*HOUR) for t,l,*_ in a)
ld = sum(not (BASE <= l < BASE + 24*HOUR) for t,l,*_ in a)
print("rows,bad,negative,utc_out_event,utc_out_receive,duplicates", len(a),bad,neg,td,ld,len(a)-len(set(a)))
lag = sorted(l-t for t,l,*_ in a)
print("lag_us p00 p50 p95 max", *(lag[int((len(a)-1)*q)] for q in (0,.5,.95,1)))
valid = [
    (i,x) for i,x in enumerate(a)
    if 0 < x[2] <= x[3] and x[4] >= 0 and x[5] >= 0 and x[1] >= x[0]
    and BASE <= x[0] < BASE+24*HOUR and BASE <= x[1] < BASE+24*HOUR
]

def select(j):
    s = sorted((x[j],i,x[1]) for i,x in valid)
    z = [x[0] for x in s]
    result = []
    for k in range(1,25):
        t = BASE + k*HOUR
        i = bisect_left(z,t)-1
        result.append(s[i] if i >= 0 and t-z[i] <= 60*10**6 else None)
    return result

x,y = select(1),select(0)
print("received,exchange,changed,early",
      sum(a is not None for a in x), sum(b is not None for b in y),
      sum(a != b and (a is None or b is None or a[1] != b[1]) for a,b in zip(x,y)),
      sum(b is not None and b[2] >= BASE + k*HOUR for k,b in enumerate(y,1)))
