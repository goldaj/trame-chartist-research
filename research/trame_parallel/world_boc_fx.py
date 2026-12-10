"""Audit dated BoC Valet snapshots, without assuming when any rate was released."""
from collections import Counter
import csv
from datetime import date,datetime,time,timezone
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
import json
import sys
from zoneinfo import ZoneInfo
NY=ZoneInfo("America/Toronto")
FIELDS={'FXUSDCAD':'Canadian dollars per US dollar',
        'FXCHFCAD':'Canadian dollars per Swiss franc','FXEURCAD':'Canadian dollars per euro'}
LO,HI=date(2017,5,1),date(2021,12,31)


def box(d):
    return datetime.combine(d,time(16,30),tzinfo=NY).astimezone(timezone.utc)


def ecb(path):
    out={}
    for row in csv.DictReader(path.open(encoding="utf-8-sig")):
        d=date.fromisoformat(row['TIME_PERIOD'])
        x=Decimal(row['OBS_VALUE'])
        assert LO<=d<=HI and d not in out and x.is_finite() and x>0
        out[d]=x
    return out


def main(root):
    assert [box(date(2021,3,d)).hour for d in (12,15)]==[21,20]
    assert [box(date(2021,11,d)).hour for d in (5,8)]==[20,21]
    p=root/"boc-private.json";raw=p.read_bytes()
    doc=json.loads(raw)
    for k,v in FIELDS.items():
        assert doc["seriesDetail"][k]["metadata"]==dict(unit=v,frequency="Business daily")
    vals={}; skipped=0; last=LO
    for o in doc["observations"]:
        d=date.fromisoformat(o["d"])
        assert last<=d<=HI and d not in vals and d.weekday()<5
        last=d
        x=[o.get(k,{}).get("v") for k in FIELDS]
        if any(v is None or v=="" for v in x):
            skipped+=1;continue
        a,b,c=map(Decimal,x)
        assert all(v.is_finite() and v>0 for v in (a,b,c))
        vals[d]=(a/b,c/b)
    clocks=Counter(box(d).strftime("%H:%M") for d in vals)
    dates=list(vals)
    gaps=Counter((b-a).days for a,b in zip(dates,dates[1:]))
    out=dict(sha256=sha256(raw).hexdigest(),joint_complete=len(vals),incomplete=skipped,
         first=str(min(vals)),last=str(max(vals)),by_year=dict(Counter(d.year for d in vals)),
         ordinary_clock_utc=dict(clocks),calendar_gaps=dict(gaps),actual_first_publications_verified=0)
    files=[root/f"ecb-{c}-private.csv" for c in ("CHF","USD")]
    if all(p.is_file() for p in files):
        a,b=map(ecb,files); t=sorted(set(a)&set(b)&set(vals));f=[a[d]/b[d] for d in t];g=[vals[d][0] for d in t]
        s=lambda x,y:(x>y)-(x<y)
        out["ecb"]=dict(matched=len(t),agreement=sum(s(a,b)==s(c,d) for a,b,c,d in zip(f[1:],f,g[1:],g)),
                          comparable_changes=max(0,len(t)-1))
    else:out["ecb"]=None
    print(json.dumps(out,indent=2,sort_keys=True))


if __name__=="__main__":
    main(Path(sys.argv[1]))
