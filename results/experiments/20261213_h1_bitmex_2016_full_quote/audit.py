import csv,gzip,io,json,re,sys
from bisect import bisect_right
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from statistics import median
data=Path(sys.argv[1]).read_bytes()
assert len(data)==762205
assert sha256(data[:131072]).hexdigest()=='c4b7c62226c92dff22d457d6a6f0d1ee81f7ddca1ab8456c86b963dce17c0e38'
rows=csv.DictReader(io.StringIO(gzip.decompress(data).decode()))
assert rows.fieldnames==['timestamp','symbol','bidSize','bidPrice','askPrice','askSize']
n=0;z=0;s=set();ticks=[];valid=[];hundred=0;positive=0;heights=set();crossed=0;locked=0
last_top=None;same_distinct=0
for r in rows:
    n+=1;s.add(r['symbol'])
    if r['symbol']!='XBTUSD':continue
    stamp=r['timestamp'];assert re.fullmatch(r'2016-11-08D\d\d:\d\d:\d\d\.\d{9}',stamp)
    sec=int(stamp[11:13])*3600+int(stamp[14:16])*60+int(stamp[17:19])
    t=sec*10**9+int(stamp[20:]);assert 0<=t<86400*10**9
    payload=tuple(r[k] for k in ('bidSize','bidPrice','askPrice','askSize'))
    if ticks and ticks[-1]==t:same_distinct+=int(payload!=last_top)
    last_top=payload
    ticks.append(t)
    try:bs,b,a,az=(Decimal(r[k]) for k in ('bidSize','bidPrice','askPrice','askSize'))
    except Exception:z+=1;continue
    if not (b>0 and a>0 and bs>0 and az>0):z+=1;continue
    if b>a:crossed+=1;continue
    if a==b:locked+=1;continue
    valid.append(t);heights.add(sec//3600)
    for sz in (bs,az):
        assert sz==int(sz)
        positive+=1;hundred+=int(sz%100==0)
assert len(ticks)>0 and sorted(ticks)==ticks
ages=[]
for cutoff in [3600*(i+1)-300 for i in range(24)]:
    j=bisect_right(valid,cutoff*10**9)-1
    if j>=0:ages.append((cutoff*10**9-valid[j])/1e9)
print(json.dumps(dict(file_bytes=len(data),sha256=sha256(data).hexdigest(),symbols=len(s),rows=n,
 xbtusd=len(ticks),same_event_time=sum(b==a for a,b in zip(ticks,ticks[1:])),same_timestamp_different_quote=same_distinct,bid_ask_valid=len(valid),missing_or_zero=z,locked=locked,crossed=crossed,
 positive_size_fields=positive,multiples_of_100=hundred,hours_with_quotes=len(heights),
 cutoffs=len(ages),age_median_s=median(ages),age_max_s=max(ages)),indent=2))
