from urllib.request import urlopen, Request
from urllib.parse import urlencode
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json,sys,math

api="https://www.deribit.com/api/v2/public/get_volatility_index_data"
def epoch(s):
 return int(datetime.fromisoformat(s+"+00:00").timestamp()*1000)
def date(t):
 return datetime.fromtimestamp(t/1000,timezone.utc).isoformat()
raw=Path(sys.argv[1]);raw.mkdir(parents=True,exist_ok=True)
expected="113b990720b00841a2d0a7a4efc85bd85495167197e66439cfe9c231a8ef2dba"
a,b=epoch("2021-04-01T00:00:00"),epoch("2021-04-03T00:00:00")
def fetch(step):
 u=api+"?"+urlencode(dict(currency="BTC",start_timestamp=a,end_timestamp=b,resolution=step))
 with urlopen(Request(u,headers={"accept":"application/json"}),timeout=10) as r:
  return r.read(1048576),r.status
def decode(blob,step):
 z=json.loads(blob)["result"]; rows=z["data"]; 
 assert all(len(rr)==5 and all(math.isfinite(x) for x in rr) for rr in rows)
 t=sorted({rr[0] for rr in rows})
 return {r[0]:r[1:] for r in rows if a<=r[0]<=b},dict(rows=len(rows),first=date(t[0]) if t else None,last=date(t[-1]) if t else None,gaps=sum(y-x!=step*1000 for x,y in zip(t,t[1:])),dupes=len(rows)-len(t),outside=sum(not a<=r[0]<=b for r in rows),continuation=z["continuation"])
old=raw/"april.json"
cache=old.exists()
if cache:
 blob=old.read_bytes()
 assert sha256(blob).hexdigest()==expected
else:
 blob,status=fetch("3600")
 assert status==200
 (raw/"hourly_retry.json").write_bytes(blob)
hour,meta=decode(blob,3600)
out=dict(hour=dict(meta,cache=cache,sha256=sha256(blob).hexdigest(),matches_parent=sha256(blob).hexdigest()==expected),resolutions={})
for label,count in [("43200",12),("1D",24)]:
 try:
  payload,status=fetch(label)
  (raw/(label+".json")).write_bytes(payload)
  data,met=decode(payload,count*3600)
  tests={}
  for mode,offset in [("start",0),("last_hour",-(count-1)),("end",-count)]:
   tally=dict(complete=0,all_equal=0,close_equal=0)
   for t,y in data.items():
    h=[hour.get(t+(offset+i)*3600000) for i in range(count)]
    if None in h:continue
    candidate=[h[0][0],max(r[1] for r in h),min(r[2] for r in h),h[-1][3]]
    equal=[abs(a-b)<=1e-8 for a,b in zip(candidate,y)]
    tally["complete"]+=1;tally["all_equal"]+=all(equal);tally["close_equal"]+=equal[3]
   tests[mode]=tally
  out["resolutions"][label]=dict(met,http=status,sha256=sha256(payload).hexdigest(),tests=tests)
 except Exception as e:
  out["resolutions"][label]=dict(error=type(e).__name__,http=getattr(e,"code",None),reason=str(getattr(e,"reason",e))[:120])
print(json.dumps(out,indent=2))
