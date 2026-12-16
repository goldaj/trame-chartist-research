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
H=3600000
limit=epoch("2022-01-01T00:00:00")
def request(a,b,res,name):
 assert b+H<limit
 u=api+"?"+urlencode(dict(currency="BTC",start_timestamp=a,end_timestamp=b,resolution=res))
 with urlopen(Request(u,headers={"accept":"application/json"}),timeout=4) as r:
  data=r.read(1048576); code=r.status
 (raw/(name+".json")).write_bytes(data)
 z=json.loads(data)["result"]
 return z,code,sha256(data).hexdigest()
out=dict(months={},cross={},hourly=0,expected=0)
all_hours={}
for m in range(4,13):
 k=f"2021-{m:02}"
 a=epoch(k+"-01T00:00:00")
 end=epoch(f"2021-{m+1:02}-01T00:00:00") if m<12 else limit-H
 expect=set(range(a,end,H));out["expected"]+=len(expect)
 try:
  z,status,h=request(a,end-1,"3600",k)
  rows=z["data"];times=set(x[0] for x in rows)
  valid={r[0]:r[1:] for r in rows if r[0] in expect and len(r)==5 and all(math.isfinite(x) for x in r) and r[2]>=max(r[1],r[4]) and r[3]<=min(r[1],r[4]) and r[3]>0}
  all_hours.update(valid);out["hourly"]+=len(valid)
  out["months"][k]=dict(expected=len(expect), valid=len(valid), holes=len(expect-valid.keys()),bad_or_outside=len(times-valid.keys()),duplicates=len(rows)-len(times),continuation=z["continuation"],sha256=h,http=status)
 except Exception as e:
  out["months"][k]=dict(expected=len(expect),error=type(e).__name__,http=getattr(e,"code",None))
for day in ("2021-06-15","2021-11-15"):
 t=epoch(day+"T00:00:00")
 try:
  z,status,h=request(t,t,"1D",day)
  out["cross"][day]=dict(rows=len(z["data"]),sha256=h,http=status,tests={})
  if len(z["data"])!=1 or z["data"][0][0]!=t:continue
  p=z["data"][0][1:]
  for key,offset in [("start",0),("last_hour",-23),("end",-24)]:
   candles=[all_hours.get(t+(offset+j)*H) for j in range(24)]
   if None in candles:out["cross"][day]["tests"][key]=None;continue
   calc=[candles[0][0],max(x[1] for x in candles),min(x[2] for x in candles),candles[-1][3]]
   out["cross"][day]["tests"][key]=all(abs(x-y)<=1e-8 for x,y in zip(p,calc))
 except Exception as e:
  out["cross"][day]=dict(error=type(e).__name__,http=getattr(e,"code",None))
print(json.dumps(out,indent=2))
