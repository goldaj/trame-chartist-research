from urllib.request import Request,urlopen
import json,sys,hashlib,math
from collections import Counter
from zoneinfo import ZoneInfo
from pathlib import Path
from datetime import datetime,timezone
def ts(d):
 return int(datetime.fromisoformat(d).replace(tzinfo=timezone.utc).timestamp())
a,b=ts("2019-01-01"),ts("2022-01-01")
url=f"https://query1.finance.yahoo.com/v8/finance/chart/GBTC?period1={a}&period2={b}&interval=1d&events=split"
if len(sys.argv)>1:
 raw=Path(sys.argv[1]).read_bytes()
else:
 with urlopen(Request(url,headers={"Accept":"application/json","User-Agent":"TRAME research data check"}),timeout=10) as r:
  raw=r.read(1000001);assert r.geturl()==url and len(raw)<=1000000
root=json.loads(raw)["chart"]
assert root["error"] is None
q=root["result"][0]
m=q["meta"]
assert m["symbol"]=="GBTC" and m["currency"]=="USD" and m["exchangeTimezoneName"]=="America/New_York"
date=lambda v:datetime.fromtimestamp(v,timezone.utc).date().isoformat()
days=[date(d) for d in q["timestamp"]]
assert q["timestamp"]==sorted(set(q["timestamp"])) and all(a<=x<b for x in q["timestamp"])
v=q["indicators"]["quote"][0]
for o,h,l,c,w in zip(*(v[k] for k in ("open","high","low","close","volume")),strict=True):
 assert all(math.isfinite(x) for x in (o,h,l,c,w)) and 0<l<=min(o,c)<=max(o,c)<=h and w>=0
local=[datetime.fromtimestamp(t,ZoneInfo("America/New_York")) for t in q["timestamp"]]
assert all(d.weekday()<5 for d in local)
assert len(local)==len({d.date() for d in local})
ev=list(q.get("events",{}).get("splits",{}).values())
print(json.dumps(dict(n=len(days), sha256=hashlib.sha256(raw).hexdigest(),
 exchange=m.get("exchangeName"),split_events=len(ev),
 by_year=dict(Counter(d.year for d in local)),
 local_clock=dict(Counter(d.strftime("%H:%M") for d in local)),
 zero_volume=sum(x==0 for x in v["volume"])),indent=2))
if len(sys.argv)==1 and (dest:=__import__("os").environ.get("TRAME_PRIVATE_RAW")):Path(dest).write_bytes(raw)
