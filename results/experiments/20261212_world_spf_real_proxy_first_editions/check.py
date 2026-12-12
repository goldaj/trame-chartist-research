import csv,json,sys
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timedelta
from decimal import Decimal
P=[("2020-11-16",212,"2020–29"),("2021-02-12",220,"2021–30"),
   ("2021-05-14",230,"2021–30"),("2021-08-13",244,"2021–30")]
raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=="d1111ffb985ea76a3291f0f006cca652c8f8126811e932182b507e2ce86f695d"
rates={}
for q in csv.DictReader(raw.decode("utf-8-sig").splitlines()):
    d=datetime.strptime(q["date"],"%m/%d/%Y")
    assert d not in rates and datetime(2020,10,1)<=d<=datetime(2021,9,30)
    rates[d]=tuple(int(100*Decimal(q[f"{k}_hs_cmt_10yr"])) for k in ("nominal","real"))
out=[]
for d,cpi,window in P:
    x=datetime.fromisoformat(d)
    m=max(k for k in rates if k+timedelta(days=1,hours=6)<=x)
    n,r=rates[m]
    gap=n-r-cpi
    assert gap==(n-cpi)-r
    out.append(dict(release=d,market_date=m.date().isoformat(),forecast_calendar=window,
        proxy_minus_tips_bp=gap,same_direction=(n-cpi>0)==(r>0),
        cutoff_assumed_utc=(x+timedelta(days=1,hours=6)).isoformat()))
print(json.dumps(dict(editions=out,calendar_exposure_hours=30*len(out),
   changed_relative_sign=sum((a['proxy_minus_tips_bp']>0)!=(b['proxy_minus_tips_bp']>0) for a,b in zip(out,out[1:]))),indent=2))
