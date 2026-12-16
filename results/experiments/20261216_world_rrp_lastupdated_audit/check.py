import collections as c
import datetime as dt
import hashlib
import json
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

raw = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest() == "ee67327bb7197773637a3c324748854722ef7f03377febc7738e06cd7d51aaa1"
rows = [r for r in json.loads(raw)["repo"]["operations"]
        if (r["operationType"],r["term"],r["auctionStatus"],r["closeTime"]) ==
           ("Reverse Repo","Overnight","Results","13:15")
        and any(s["securityType"]=="Treasury" for s in r["details"])]
assert len({r["operationDate"] for r in rows}) == len(rows) == 751
tz=ZoneInfo("America/New_York")
bins=c.Counter()
years=c.defaultdict(c.Counter)
examples=[]
for r in rows:
    d=dt.date.fromisoformat(r["operationDate"])
    s=r.get("lastUpdated")
    if not s:
        bins["missing"]+=1
        continue
    u=dt.datetime.fromisoformat(s)
    assert u.tzinfo is None
    t=dt.datetime.combine(d,dt.time(13,15))
    delay=(u-t).total_seconds()
    named=dict(same_day=u.date()==d,before_close=delay<0,within_2min=0<=delay<=120,
               within_15min=0<=delay<=900,after_1400=delay>2700,
               at_or_after_next_utc_midnight=u.replace(tzinfo=tz).astimezone(dt.timezone.utc).date()>d)
    bins.update({k:int(v) for k,v in named.items()})
    years[d.year].update({k:int(v) for k,v in named.items()})
    years[d.year]["n"]+=1
    bins[u.replace(tzinfo=tz).tzname()]+=1
    if delay<0 or delay>2700:
        examples.append([str(d),s])
print(json.dumps(dict(n=len(rows),bins=bins,years=years,examples=sorted(examples)),indent=2))
