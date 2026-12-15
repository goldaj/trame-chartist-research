import csv, io, json, calendar, hashlib, sys, zipfile
from pathlib import Path
from datetime import datetime, timezone, timedelta
from decimal import Decimal
P=Path(sys.argv[1])
def check(p,month):
    name=p.name
    side=Path(str(p)+".CHECKSUM").read_text().split()
    assert len(side)==2 and side[1]==name
    data=p.read_bytes()
    assert hashlib.sha256(data).hexdigest()==side[0]
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        assert z.namelist()==[name[:-4]+".csv"]
        raw=z.read(z.namelist()[0]).decode()
    expected=[int((month+timedelta(days=i)).timestamp())*1000 for i in range(calendar.monthrange(month.year,month.month)[1])]
    rows=[]
    for r in csv.reader(io.StringIO(raw)):
        assert len(r)==12
        t=int(r[0]); end=int(r[6])
        assert t in expected and end==t+86400000-1
        o,h,l,c=map(Decimal,r[1:5])
        assert all(x.is_finite() and x>0 for x in (o,h,l,c))
        assert l<=min(o,c)<=max(o,c)<=h
        rows.append(t)
    assert rows==sorted(set(rows))
    return rows,side[0]
out={};allrows=[]
for yr in (2020,2021):
    stats=dict(months=0,days=0,expected=365+calendar.isleap(yr),issues={},sha256={})
    for mon in range(1,13):
        ym=f"{yr}-{mon:02d}"
        try:
            rr,sha=check(P/f"ZECUSDT-1d-{ym}.zip",datetime(yr,mon,1,tzinfo=timezone.utc))
        except (OSError,ValueError,AssertionError,zipfile.BadZipFile,ArithmeticError) as e:
            stats['issues'][ym]='incomplete' if isinstance(e,FileNotFoundError) else type(e).__name__
            continue
        stats['months']+=1;stats['days']+=len(rr);stats['sha256'][ym]=sha
        allrows+=rr
    out[yr]=stats
out['adjacent_utc_pairs']=sum(b-a==86400000 for a,b in zip(allrows,allrows[1:]))
print(json.dumps(out,indent=2))
