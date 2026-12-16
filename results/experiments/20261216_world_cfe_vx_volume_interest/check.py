from urllib.request import urlopen
import csv, json
from hashlib import sha256
from pathlib import Path
from datetime import datetime,date,timedelta

URL="https://cdn.cboe.com/data/us/futures/market_statistics/historical_data/cfevoloi.csv"
root=Path("world_cfe_vx_volume")
root.mkdir(exist_ok=True)
with urlopen(URL,timeout=10) as f:
 assert f.status==200 and f.geturl()==URL
 f.readline(10000)
 head=next(csv.reader([f.readline(10000).decode()]))
 assert head[:3]==["Date","VOLATILITY INDEX VOLUME","VOLATILITY INDEX OI"]
 data={}
 last=None
 duplicates=0
 blanks=[0,0]
 for _,r in enumerate(csv.reader((line.decode() for line in f))):
  if not r or not r[0].strip():continue
  t=datetime.strptime(r[0],"%m/%d/%Y").date()
  assert last is None or t>=last
  last=t
  if t.year<2017:continue
  if t.year>=2022:break
  if t in data:duplicates+=1;continue
  counts=tuple(int(v) if v.strip() else None for v in r[1:3])
  assert all(v is None or v>=0 for v in counts)
  data[t]=counts
assert len(data)>1000 and last.year==2022
rows="\n".join(f"{t.isoformat()},{'' if v is None else v},{'' if o is None else o}" for t,(v,o) in data.items())+"\n"
f=root/"cfe_vx_2017_2021.csv"
f.write_text(rows)
result={}
for yr in range(2017,2022):
 d={k:v for k,v in data.items() if k.year==yr}
 begin,end=date(yr,1,1),date(yr+1,1,1)
 days=[begin+timedelta(days=i) for i in range((end-begin).days)]
 result[yr]=dict(rows=len(d),both_present=sum(all(a is not None for a in v) for v in d.values()),
  weekdays_absent=sum(k.weekday()<5 and k not in d for k in days),
  weekends=sum(k.weekday()>=5 for k in d),
  nonzero_volume=sum(v is not None and v>0 for v,o in d.values()),
  nonzero_oi=sum(o is not None and o>0 for v,o in d.values()))
print(json.dumps(dict(pre2022_sha256=sha256(rows.encode()).hexdigest(),
 duplicates=duplicates,years=result),indent=2))
