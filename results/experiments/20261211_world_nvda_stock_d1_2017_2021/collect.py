from urllib.request import Request,urlopen
import json,sys,hashlib,math
from collections import Counter
from zoneinfo import ZoneInfo
from pathlib import Path
from datetime import datetime,timezone
def ts(d):
 return int(datetime.fromisoformat(d).replace(tzinfo=timezone.utc).timestamp())
a,b=ts("2017-01-01"),ts("2022-01-01")
url=f"https://query1.finance.yahoo.com/v8/finance/chart/NVDA?period1={a}&period2={b}&interval=1d&events=split"
if len(sys.argv)>1:
 raw=Path(sys.argv[1]).read_bytes()
else:
 with urlopen(Request(url,headers={"Accept":"application/json","User-Agent":"TRAME research data check"}),timeout=10) as r:
  raw=r.read(1000001);assert r.geturl()==url and len(raw)<=1000000
root=json.loads(raw)["chart"]
assert root["error"] is None
q=root["result"][0]
m=q["meta"]
assert m["symbol"]=="NVDA" and m["currency"]=="USD" and m["exchangeTimezoneName"]=="America/New_York"
date=lambda v:datetime.fromtimestamp(v,timezone.utc).date().isoformat()
days=[date(d) for d in q["timestamp"]]
assert q["timestamp"]==sorted(set(q["timestamp"])) and all(a<=x<b for x in q["timestamp"])
v=q["indicators"]["quote"][0]
for o,h,l,c,w in zip(*(v[k] for k in ("open","high","low","close","volume")),strict=True):
 assert all(math.isfinite(x) for x in (o,h,l,c,w)) and 0<l<=min(o,c)<=max(o,c)<=h and w>=0
ev=list(q["events"]["splits"].values())
assert len(ev)==1 and date(ev[0]["date"])=="2021-07-20" and ev[0]["numerator"]==4 and ev[0]["denominator"]==1
i,j=[days.index(k) for k in ("2021-07-19","2021-07-20")]
ret=[v[f][j]/v["close"][i]-1 for f in ("open","close")]
local=[datetime.fromtimestamp(t,ZoneInfo("America/New_York")) for t in q["timestamp"]]
assert all(d.weekday()<5 for d in local)
assert len(local)==len({d.date() for d in local})
assert all((d.hour,d.minute)==(9,30) for d in local)
assert "2018-12-05" not in days and "2020-12-24" in days
closes=v["close"]
r=[abs(y/x-1) for x,y in zip(closes,closes[1:])]
print(json.dumps(dict(n=len(days), sha256=hashlib.sha256(raw).hexdigest(),
 split_iso=datetime.fromtimestamp(ev[0]["date"],timezone.utc).isoformat(),
 stock_close_to_open_pct=100*ret[0],stock_close_to_close_pct=100*ret[1],
 by_year=dict(Counter(d.year for d in local)),
 utc_open_hours=dict(Counter(datetime.fromtimestamp(t,timezone.utc).strftime("%H:%M") for t in q["timestamp"])),
 count_abs_close_return_gt_40pct=sum(x>.4 for x in r),
 maximum_abs_close_return=max(r)),indent=2))
if len(sys.argv)==1 and (dest:=__import__("os").environ.get("TRAME_PRIVATE_RAW")):Path(dest).write_bytes(raw)
