from datetime import datetime,date,timedelta,timezone
from zoneinfo import ZoneInfo
from pathlib import Path
import csv,sys,json,hashlib
f=Path(sys.argv[1])
with f.open() as s:
 rows={r['date']:{k:float(v) for k,v in r.items() if k!='date' and v!='.'} for r in csv.DictReader(s)}
start=date(2017,1,1);end=date(2022,1,1)
assert set(rows)=={(start+timedelta(days=i)).isoformat() for i in range((end-start).days) if (start+timedelta(days=i)).weekday()<5}
names=('DCPF3M','DCPN3M','RIFSPPAAAD90NB')
overlap={f'{a}/{b}':sum(a in r and b in r for r in rows.values()) for i,a in enumerate(names) for b in names[i+1:]}
ready={d:r for d,r in rows.items() if len(r)==3}
qr={}
for i,a in enumerate(names):
 for b in names[i+1:]:
   x={d:round((r[a]-r[b])*100,4) for d,r in ready.items() if '2020-03-01'<=d<='2020-04-30'}
   qr[a+'-'+b]={'n':len(x),'min_bp':min(x.values()),'max_bp':max(x.values()),'peak_date':max(x,key=x.get)}
z=ZoneInfo('America/New_York')
before=datetime(2020,6,5,9,45,tzinfo=z).astimezone(timezone.utc)
after=datetime(2020,6,5,13,0,tzinfo=z).astimezone(timezone.utc)
hours=[h for h in range(24) if before<datetime(2020,6,5,h,tzinfo=timezone.utc)<after]
out=dict(sha=hashlib.sha256(f.read_bytes()).hexdigest(),table_rows=len(rows),numeric={k:sum(k in r for r in rows.values()) for k in names},overlap=overlap,complete=len(ready),mar_apr_num=qr,clock_example=[before.isoformat(),after.isoformat()], displaced_hourly_origins=hours)
print(json.dumps(out))
