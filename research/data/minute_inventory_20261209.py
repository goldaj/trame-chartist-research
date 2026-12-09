"""Audit stand-alone pre-2022 minute files without reading the hourly reserve."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import csv,gzip,json,collections
rows=[]
for p in sorted(Path('input').glob('BTCUSD_bitstamp_1min_20[12][0-9].csv.gz')):
    y=int(p.name[-11:-7])
    if not 2012<=y<=2021:continue
    stamp=[];zero=0;bad=0;hours=collections.Counter();nz=collections.Counter()
    with gzip.open(p,'rt') as f:
        for i,r in enumerate(csv.reader(f)):
            if not i:
                assert r==['datetime_utc','open','high','low','close','volume'];continue
            ts=datetime.fromisoformat(r[0]); n=int(ts.timestamp())
            assert ts.year==y and n%60==0 and (not stamp or n>stamp[-1])
            v=float(r[5]);zero+=v==0;bad+=v<0;stamp.append(n);hours[n//3600]+=1;nz[n//3600]+=v>0
    assert stamp and max(hours.values())<=60 and bad==0
    full={k for k,v in hours.items() if v==60}
    days=collections.Counter(k//24 for k in full)
    rows.append(dict(year=y,rows=len(stamp),first_ts=stamp[0],last_ts=stamp[-1],zero_volume=zero,
       interior_gap_minutes=(stamp[-1]-stamp[0])//60+1-len(stamp),full_hours=len(full),
       full_hours_with_trade=sum(nz[k]>0 for k in full),full_days=sum(v==24 for v in days.values()),
       file_sha256=sha256(p.read_bytes()).hexdigest()))
assert [r['year'] for r in rows]==list(range(2012,2022))
print(json.dumps(rows,sort_keys=True,indent=2))
