from urllib.request import Request,urlopen
import json,sys,hashlib,math
from pathlib import Path
from datetime import datetime,timezone
def ts(d):
 return int(datetime.fromisoformat(d).replace(tzinfo=timezone.utc).timestamp())
a,b=ts("2021-07-12"),ts("2021-07-27")
url=f"https://query1.finance.yahoo.com/v8/finance/chart/NVDA?period1={a}&period2={b}&interval=1d&events=split"
if len(sys.argv)>1:
 raw=Path(sys.argv[1]).read_bytes()
else:
 with urlopen(Request(url,headers={"Accept":"application/json","User-Agent":"TRAME research data check"}),timeout=10) as r:
  raw=r.read(100001);assert r.geturl()==url and len(raw)<=100000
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
print(json.dumps(dict(n=len(days), sha256=hashlib.sha256(raw).hexdigest(),
 split_iso=datetime.fromtimestamp(ev[0]["date"],timezone.utc).isoformat(),
 stock_close_to_open_pct=100*ret[0],stock_close_to_close_pct=100*ret[1],
 candle_index_utc=datetime.fromtimestamp(q["timestamp"][j],timezone.utc).isoformat()),indent=2))
