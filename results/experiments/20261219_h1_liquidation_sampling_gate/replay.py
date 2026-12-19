import csv, gzip, hashlib, sys, json
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
ROOT=Path(sys.argv[1])
H=3_600_000_000
U=1_000_000
SYMBOL="BTCUSDT"
def analyze(month):
    start=int(datetime(2021,int(month),1,tzinfo=timezone.utc).timestamp())*U
    path=ROOT/f"{month}.gz"
    with gzip.open(path,"rt",newline="") as stream:
        raw=0; row=[]
        for r in csv.DictReader(stream):
            raw+=1
            if r["symbol"]==SYMBOL:
                row.append((int(r["timestamp"]),int(r["local_timestamp"]),r["id"],r["side"],r["price"],r["amount"]))
    def by_hour(col): return Counter((r[col]-start)//H for r in row)
    ex,loc=by_hour(0),by_hour(1)
    freq=Counter(r[0]//U for r in row)
    ordered=sorted(r[1] for r in row)
    delays=sorted(l-e for e,l,*_ in row)
    def percentile(x,i):return x[int((len(x)-1)*i)] if x else None
    return dict(raw=raw, btc=len(row), local_positive_hours=sum(loc[h]>0 for h in range(24)),
        local_outside=sum(v for h,v in loc.items() if not 0<=h<24),
        exchange_outside=sum(v for h,v in ex.items() if not 0<=h<24),
        rows_in_earlier_hour=sum((e-start)//H < (l-start)//H for e,l,*_ in row),
        different_hour_counts=sum(loc[h]!=ex[h] for h in range(24)),
        duplicate_exact=len(row)-len(set(row)),
        same_exchange_second_multiple=sum(x>1 for x in freq.values()),
        max_per_exchange_second=max(freq.values(),default=0),
        receive_below_exchange=sum(d<0 for d in delays),
        receive_gap_us_max=max((b-a for a,b in zip(ordered,ordered[1:])),default=None),
        exchange_to_receive_us_median=percentile(delays,.5),exchange_to_receive_us_p95=percentile(delays,.95),
        sha256=hashlib.sha256(path.read_bytes()).hexdigest())
print(json.dumps({m:analyze(m) for m in ("04","09")}, sort_keys=True))
