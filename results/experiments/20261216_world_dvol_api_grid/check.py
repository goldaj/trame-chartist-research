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
spec={"march":("2021-03-23T00:00:00","2021-03-31T23:59:59",3600),
      "april":("2021-04-01T00:00:00","2021-04-03T00:00:00",3600),
      "minutes":("2021-04-01T00:00:00","2021-04-01T02:00:00",60)}
out={};grids={}
for k,(a,b,step) in spec.items():
 u=api+"?"+urlencode(dict(currency="BTC",start_timestamp=epoch(a),end_timestamp=epoch(b),resolution=step))
 try:
  with urlopen(Request(u,headers={"accept":"application/json"}),timeout=10) as r:
   blob=r.read(1048576); status=r.status
  (raw/(k+".json")).write_bytes(blob)
  info=dict(http=status,sha256=sha256(blob).hexdigest())
  payload=json.loads(blob)
  if "result" not in payload:
   info["rpc_error"]=payload.get("error",{}).get("code")
   out[k]=info;continue
  rows=payload["result"]["data"]
  assert all(len(rr)==5 and all(math.isfinite(x) for x in rr) for rr in rows)
  ts=[rr[0] for rr in rows]; info.update(rows=len(ts), continuation=payload["result"]["continuation"],first=date(min(ts)) if ts else None,last=date(max(ts)) if ts else None)
  ordered=sorted(set(ts)); info["gaps"]=sum(y-x!=step*1000 for x,y in zip(ordered,ordered[1:]));info["dupes"]=len(ts)-len(ordered)
  info["outside"]=sum(not(epoch(a)<=q<=epoch(b)) for q in ts)
  grids[k]={z[0]:z[1:] for z in rows if epoch(a)<=z[0]<=epoch(b)}
  out[k]=info
 except Exception as ex:
  out[k]=dict(error=type(ex).__name__,http=getattr(ex,"code",None),reason=str(getattr(ex,"reason",ex))[:120])
if {"april","minutes"}<=grids.keys():
 for mode,offset in [("start_label",0),("end_label",-59*60000)]:
  tests=0;matches=0
  for t,h in grids["april"].items():
   m=[grids["minutes"].get(t+offset+i*60000) for i in range(60)]
   if None in m: continue
   tests+=1
   values=[m[0][0],max(a[1] for a in m),min(a[2] for a in m),m[-1][3]]
   matches+=all(abs(x-y)<=1e-8 for x,y in zip(h,values))
  out[mode]=dict(tests=tests, matches=matches)
print(json.dumps(out,indent=2))
