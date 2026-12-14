import calendar,csv,hashlib,io,json,sys,zipfile
from pathlib import Path
from datetime import datetime, timezone
from decimal import Decimal
def epoch(y,m):return int(datetime(y,m,1,tzinfo=timezone.utc).timestamp())
R=Path(sys.argv[1]); h=3600000; out=[]; allvalid=set()
for m in range(10,13):
 f=R/f'ETHUSDT-1h-2019-{m:02}.zip'
 digest,name=Path(str(f)+'.CHECKSUM').read_text().split();assert name==f.name and hashlib.sha256(f.read_bytes()).hexdigest()==digest
 start=epoch(2019,m)*1000; required=set(range(start,start+calendar.monthrange(2019,m)[1]*24*h,h))
 valid=set();bad={};n=0
 with zipfile.ZipFile(f) as z:
  assert len(z.namelist())==1
  for r in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))):
   if r[0]=='open_time':continue
   n+=1;k=int(r[0]); end=int(r[6])
   o,hi,lo,cl,vol=map(Decimal,r[1:6])
   reason='month_or_grid' if k not in required else 'duration' if end-k!=h-1 else 'duplicate' if k in valid else 'invalid_ohlc' if not (0<lo<=min(o,cl)<=max(o,cl)<=hi and vol>=0) else None
   if reason:bad[reason]=bad.get(reason,0)+1;continue
   valid.add(k)
 assert not (valid&allvalid)
 allvalid |= valid
 out.append(dict(month=m,sha256=digest,valid=len(valid),expected=len(required),rows=n,defects=bad))
E=epoch(2020,1)*1000; A=epoch(2019,10)*1000
assert all(A<=i<E for i in allvalid)
elig=sum(all(j in allvalid for j in range(o-25*h,o-h,h)) for o in range(A,E,24*h))
print(json.dumps(dict(months=out,valid=len(allvalid),expected=(E-A)//h,complete_24h_windows_with_1h_lag=elig)))
