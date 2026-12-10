"""Audit dated S&P 500 holiday and freshness states, not a directional fit."""
import csv,math,json,sys
from bisect import bisect_right
from datetime import date,datetime,time,timedelta,timezone
from hashlib import sha256
from io import StringIO
from pathlib import Path
from zoneinfo import ZoneInfo
from collections import Counter
PIN="6bd237336890067e23a4b81fb0b690a6b955477b74f0e71488859452ac27f450"
NY=ZoneInfo("America/New_York")
START=date(2017,1,1);END=date(2022,1,1)
def read(path):
    raw=Path(path).read_bytes();assert sha256(raw).hexdigest()==PIN
    x={};nulls={}
    for row in csv.DictReader(StringIO(raw.decode("utf8"))):
        day=date.fromisoformat(row["observation_date"])
        assert START<=day<END and day.weekday()<5 and day not in x and day not in nulls
        if row["SP500"] in ("","."):nulls[day]=True;continue
        p=float(row["SP500"]);assert math.isfinite(p) and p>0
        x[day]=p
    return x,nulls
def clock(d):
    return int(datetime.combine(d+timedelta(days=1),time(),NY).timestamp())
def audit(path):
    x,blank=read(path);dates=sorted(x);ts=[clock(d) for d in dates]
    assert all(a<b for a,b in zip(ts,ts[1:]))
    start=int(datetime.combine(START,time(),timezone.utc).timestamp())
    stop=int(datetime.combine(END,time(),timezone.utc).timestamp())
    widths=Counter((b-a).days for a,b in zip(dates,dates[1:]))
    out={}
    for h in (3600,86400):
        c=Counter();last=-1
        for t in range(start,stop,h):
            i=bisect_right(ts,t)-1
            if i>=1:
                c["new" if i!=last else "held"]+=1
                c["more_48h"]+=t-ts[i]>48*3600
                c["more_72h"]+=t-ts[i]>72*3600
            else:c["not_enough_observations"]+=1
            last=i
        out[h]=dict(c)
    return dict(observed=len(x),explicit_blank=len(blank),separations=widths,clock_gated=out,pin=PIN)
if __name__=="__main__":print(json.dumps(audit(sys.argv[1]),sort_keys=True,indent=2))
