from pathlib import Path
from datetime import datetime, date, time, timedelta, timezone
from decimal import Decimal
from zoneinfo import ZoneInfo
from collections import Counter
import csv, sys, hashlib
start,end=date(2020,10,1),date(2020,12,31)
H=timedelta(hours=1)
D=timedelta(days=1)
UTC=timezone.utc

def table(p,dt,fmt,col):
    with open(p,encoding="utf-8-sig",newline="") as f:
        out={}
        for r in csv.DictReader(f):
            t=datetime.strptime(r[dt],fmt).date()
            if start<=t<=end and r.get(col) not in (None,"","N/A","."):
                assert t not in out
                out[t]=Decimal(r[col])
        return out

def ceil_day(t):
    x=datetime.combine(t.date(),time(),UTC)
    return x if t==x else x+D

def sign(x):
    return int(x>0)-int(x<0)

def main(ukfile,usfile):
    uk=table(ukfile,"DATE","%d %b %Y","IUDMRZC")
    us=table(usfile,"date","%m/%d/%Y","real_hs_cmt_10yr")
    grid=sorted(uk.keys()|us.keys())
    both=sorted(uk.keys()&us.keys())
    ukseq=sorted(uk)
    nxt=dict(zip(ukseq,ukseq[1:]))
    stats=Counter()
    for a,b in zip(grid,grid[1:]):
        if not (a in uk and a in us and b in uk and b in us):continue
        s,j=sign(uk[b]-uk[a]),sign(us[b]-us[a])
        stats[(b.month,"flat" if not s*j else "opposed" if s*j<0 else "agree")]+=1
    hours,days,extra=Counter(),Counter(),Counter()
    uk_timezone=ZoneInfo("Europe/London")
    for d in both:
        if d not in nxt:continue
        obs=datetime.combine(d,time(),UTC)
        us_first=obs+D+6*H
        uk_first=datetime.combine(nxt[d],time(12),uk_timezone).astimezone(UTC)
        joint=max(us_first,uk_first)
        hours[int((joint-obs)/H)]+=1
        days[(ceil_day(joint)-obs).days]+=1
        extra[int((ceil_day(uk_first)-joint)/H)]+=1
    print(len(uk),len(us),len(both),[a.isoformat() for a in sorted(uk.keys()-us.keys())],[a.isoformat() for a in sorted(us.keys()-uk.keys())])
    print("transitions",sorted(stats.items()))
    print("hours",sorted(hours.items()),"first UTC midnight",sorted(days.items()),"extra hourly hours if UK guarded",sorted(extra.items()))
    for p in (ukfile,usfile): print(Path(p).name,hashlib.sha256(Path(p).read_bytes()).hexdigest())

if __name__=="__main__":
    main(*sys.argv[1:])
