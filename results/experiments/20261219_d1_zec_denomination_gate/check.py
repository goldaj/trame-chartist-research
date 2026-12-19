from datetime import datetime, timezone, timedelta
from collections import Counter
import csv, io, calendar, hashlib, sys, zipfile
from decimal import Decimal
from pathlib import Path
p=Path(sys.argv[1]); day=86400000
symbols=("ZECBTC","ZECUSDT","BTCUSDT")
all_data={}
for symbol in symbols:
 data={}
 for month in (10,11,12):
  f=p/f"{symbol}-1d-2019-{month:02d}.zip"; c=f.with_suffix(".zip.CHECKSUM")
  if not f.exists() or not c.exists(): print("missing",f.name); continue
  sha=hashlib.sha256(f.read_bytes()).hexdigest()
  if sha!=c.read_text().split()[0]: print("checksum mismatch",f.name); continue
  with zipfile.ZipFile(f) as z:
   assert len(z.namelist())==1 and z.testzip() is None
   rows=list(csv.reader(io.StringIO(z.read(z.namelist()[0]).decode())))
  if not rows[0][0].isdigit(): rows.pop(0)
  begin=int(datetime(2019,month,1,tzinfo=timezone.utc).timestamp()*1000)
  expected=set(range(begin,begin+calendar.monthrange(2019,month)[1]*day,day))
  seen=set(); bad=dup=0
  for r in rows:
   t=int(r[0]); end=int(r[6]); v=Decimal(r[4])
   if t in seen: dup+=1; data.pop(t,None);continue
   seen.add(t)
   if t not in expected or end!=t+day-1 or v<=0:bad+=1;continue
   data[t]=v
  print(f.name,"missing,bad,dup",len(expected-seen),bad,dup,sha)
 all_data[symbol]=data
z,u,b=(all_data[x] for x in symbols)
common=set(z)&set(u)&set(b)
print("common",len(common))
def sg(a,b):return (a>b)-(a<b)
stats={}
for t in sorted(common):
 if t-day not in common:continue
 month=datetime.fromtimestamp(t/1000,timezone.utc).month
 a=sg(z[t],z[t-day]); sx=sg(u[t],u[t-day]); rx=sg(u[t]*b[t-day],u[t-day]*b[t])
 for key in ("all",str(month)):
  o=stats.setdefault(key,Counter())
  o["n"]+=1;o["raw_disagree"]+=a!=sx;o["ratio_disagree"]+=a!=rx
  for name,k in zip(("btc","usdt","ratio"),(a,sx,rx)):o[name+"_"+str(k)]+=1
print({k:dict(v) for k,v in stats.items()})
