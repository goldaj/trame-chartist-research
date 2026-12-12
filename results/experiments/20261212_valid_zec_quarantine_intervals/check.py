from pathlib import Path
import sys, csv, io, zipfile, json, hashlib, math
from datetime import datetime, timezone
from collections import Counter
p=Path(sys.argv[1]);m=json.loads(Path(sys.argv[2]).read_text())
H=3600_000;begin=int(datetime(2021,1,1,tzinfo=timezone.utc).timestamp()*1000)
end=int(datetime(2022,1,1,tzinfo=timezone.utc).timestamp()*1000)
good=set();wrong=Counter();delta=Counter();bad_ohlc=0
for month,row in m["months"].items():
    if "sha256" not in row:continue
    f=p/f"ZECUSDT-1h-{month}.zip";raw=f.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==row["sha256"]
    n=len(good)
    with zipfile.ZipFile(io.BytesIO(raw)) as z,z.open(f.stem+".csv") as g:
        for x in csv.reader(io.TextIOWrapper(g)):
            if not x:continue
            a=int(x[0]);b=int(x[6])
            labels=[]
            if a%H:labels.append("open")
            if b!=a+H-1:labels.append("close")
            if datetime.fromtimestamp(a/1000,timezone.utc).strftime("%Y-%m")!=month:labels.append("month")
            if labels:
                wrong["+".join(labels)]+=1
                delta[(b-a)-(H-1)]+=1
                continue
            assert begin<=a<end and a not in good
            u,h,l,c,v=map(float,x[1:6])
            bad_ohlc+=not (all(map(math.isfinite,(u,h,l,c,v))) and min(u,c)>=l>0 and max(u,c)<=h and v>=0)
            good.add(a)
    assert len(good)-n==row["rows"]
assert len(good)==m["h1"]==8743
runs=[];r=0
for a in range(begin,end,H):
    if a not in good:r+=1
    elif r:runs.append(r);r=0
if r:runs.append(r)
eligible=[a for a in range(begin+3*H,end,H) if all(a-j*H in good for j in (2,3,4))]
# At origin t, the three input closes t-1h,t-2h,t-3h have starts t-2h,t-3h,t-4h.
total=(end-(begin+4*H))//H
assert all(a>=begin+4*H for a in eligible)
print(json.dumps(dict(good=len(good),notwell=dict(wrong),duration_error_ms=dict(delta),
    invalid_ohlc=bad_ohlc,gaps=runs,eligible=len(eligible),full_grid_opportunities=total),sort_keys=True))
