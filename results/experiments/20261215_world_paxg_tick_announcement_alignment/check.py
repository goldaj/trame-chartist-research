from datetime import datetime,timezone
from decimal import Decimal
import csv,hashlib,io,json,sys,zipfile
from pathlib import Path
C=int(datetime(2021,8,26,6,tzinfo=timezone.utc).timestamp())*1000
H=3600000;W=168*H
T={};pins={}
for m in (8,9):
    p=Path(sys.argv[1])/f'PAXGUSDT-1h-2021-{m:02}.zip';b=p.read_bytes()
    h=hashlib.sha256(b).hexdigest()
    assert h==Path(str(p)+'.CHECKSUM').read_text().split()[0].lower()
    pins[p.name]=h
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        F=[n for n in z.namelist() if n.endswith('.csv')];assert len(F)==1
        for a in csv.reader(io.StringIO(z.read(F[0]).decode())):
            if not a[0].isdigit():continue
            t=int(a[0]);assert t<1640995200000
            if t%H or int(a[6])!=t+H-1:continue
            assert t not in T
            T[t]=tuple(Decimal(v) for v in a[1:5]),int(a[8])
def stats(lo,hi):
    xs=sorted(k for k in T if lo<=k and k+H<=hi)
    integral=lambda d:d==d.to_integral_value()
    s=[(k,k+H) for k in xs if k+2*H<=hi and k+H in T]
    ties=[u for t,u in s if T[t][0][-1]==T[u][0][-1]]
    return dict(n=len(xs),whole_close=sum(integral(T[k][0][-1]) for k in xs),
       whole_ohlc=sum(all(integral(d) for d in T[k][0]) for k in xs),pairs=len(s),ties=len(ties),ties_zero_trades=sum(T[k][1]==0 for k in ties))
Q={}
for i in (-1,0,1):Q[i]=dict(before=stats(C+(i-1)*W,C+i*W),after=stats(C+i*W,C+(i+1)*W))
print(json.dumps(dict(reference_utc='2021-08-26T06:00:00Z',pins=pins,week_offset=Q),indent=2))
