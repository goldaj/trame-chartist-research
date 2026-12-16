from bisect import bisect_right
from collections import Counter
from datetime import datetime,date,time,timedelta,timezone
from hashlib import sha256
from pathlib import Path
from zoneinfo import ZoneInfo
import csv,json
UTC=timezone.utc; CT=ZoneInfo("America/Chicago")
f=Path("world_cfe_vx_volume/cfe_vx_2017_2021.csv")
raw=f.read_bytes()
assert sha256(raw).hexdigest()=="54484e830a7f7cd318ca7efb2bc5347953914a6727dda2f8ad3a23343c412e7e"
ds=[date.fromisoformat(r[0]) for r in csv.reader(raw.decode().splitlines())]
assert len(ds)==1260 and all(a<b for a,b in zip(ds,ds[1:]))
def stamp(d,h,zone=UTC):
 return int(datetime.combine(d,time(h),zone).timestamp())
release=[stamp(d,10,CT) for d in ds[1:]]
guard=[stamp(d+timedelta(days=1),0) for d in ds[1:]]
assert all(a<b for a,b in zip(release,guard))
c=Counter((b-a).days for a,b in zip(ds,ds[1:]))
methods={lag:[stamp(d+timedelta(days=lag),0) for d in ds[:-1]] for lag in (1,2)}
lo=max(guard[0],*(m[0] for m in methods.values())); hi=stamp(date(2022,1,1),0)
out={}
for name,step in (("hourly_utc",3600),("daily_utc",86400)):
 m={str(k):Counter() for k in methods}
 n=0
 for t in range(lo,hi,step):
  n+=1
  i=bisect_right(release,t); j=bisect_right(guard,t)
  for k,naive in methods.items():
   q=bisect_right(naive,t)
   r=m[str(k)]
   r["newer_than_indicative"]+=q>i
   r["newer_than_guard"]+=q>j
   r["older_than_indicative"]+=q<i
   r["older_than_guard"]+=q<j
 out[name]=dict(n=n,naive=m)
print(json.dumps(dict(dated_sessions=len(ds),sessions_with_next=len(release),gap_days=c,
   declared_clock_hours_utc=Counter(datetime.fromtimestamp(t,UTC).hour for t in release),origin_audit=out),indent=2))
