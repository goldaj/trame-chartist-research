import csv, io, json, zipfile
from collections import Counter
from decimal import Decimal as D
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path

for yr in range(2017,2022):
    p=Path(f"binance_minute_5/BTCUSDT-1m-{yr}-11.zip")
    raw=p.read_bytes()
    assert sha256(raw).hexdigest()==Path(str(p)+".CHECKSUM").read_text().split()[0].lower()
    lower=int(datetime(yr,11,1,tzinfo=timezone.utc).timestamp())*1000
    upper=int(datetime(yr,12,1,tzinfo=timezone.utc).timestamp())*1000
    totals=Counter()
    ts=set()
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        assert len(z.namelist())==1
        for line in csv.reader(io.StringIO(z.read(z.namelist()[0]).decode())):
            t=int(line[0]); end=int(line[6]); assert lower<=t<upper and end==t+59999 and t%60000==0 and t not in ts
            ts.add(t)
            o,h,l,c,v=map(D,line[1:6])
            assert 0<l<=min(o,c)<=max(o,c)<=h and v>=0
            totals["all"]+=1
            if v==0:
                totals["zero"]+=1; continue
            if l==h:
                totals["flat"]+=1;continue
            first=o in (l,h);last=c in (l,h)
            totals[f"{int(first)}{int(last)}"]+=1
            if first and o!=c:
                totals["naive_eligible"]+=1
                totals["naive_opposed"]+=int((c>o)!=(o==l))
    print(yr,json.dumps(totals,sort_keys=True))
