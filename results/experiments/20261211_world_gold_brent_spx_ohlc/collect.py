from urllib.request import Request,urlopen
from urllib.parse import quote
from urllib.error import HTTPError,URLError
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
from datetime import datetime,timezone
from zoneinfo import ZoneInfo
from pathlib import Path
import math,json,hashlib,sys
P=Path(sys.argv[1]);P.mkdir(exist_ok=True,parents=True)
A=1483228800;B=1640995200
def one(symbol,expected):
 path=P/f"{symbol}.json"
 try:
  if path.exists():data=path.read_bytes()
  else:
   u=f"https://query1.finance.yahoo.com/v8/finance/chart/{quote(symbol,safe='')}?period1={A}&period2={B}&interval=1d"
   with urlopen(Request(u,headers={"Accept":"application/json","User-Agent":"TRAME research data check"}),timeout=10) as r:
    assert r.geturl()==u
    data=r.read(1000001);assert len(data)<=1000000
  z=json.loads(data)["chart"]["result"][0];m=z["meta"]
  assert m["symbol"]==symbol and m["instrumentType"]==expected and m["currency"]=="USD"
  t=z["timestamp"];q=z["indicators"]["quote"][0]; assert t==sorted(set(t)) and all(A<=i<B for i in t)
  valid=[];flags=Counter()
  for i,t0 in enumerate(t):
   o,h,l,c,v=[q[k][i] for k in ("open","high","low","close","volume")]
   flags["nonpositive_or_missing_volume"]+=int(v is None or v<=0)
   if not all(x is not None and math.isfinite(x) for x in (o,h,l,c)) or not 0<l<=min(o,c)<=max(o,c)<=h:
    flags["quarantined_ohlc"]+=1;continue
   valid.append((datetime.fromtimestamp(t0,timezone.utc),o,h,l,c))
  path.write_bytes(data)
  return [symbol,dict(identity=expected,rows=len(t),valid=len(valid),first_utc=valid[0][0].isoformat(),last_utc=valid[-1][0].isoformat(),
   sha256=hashlib.sha256(data).hexdigest(),types=dict(Counter(x[0].astimezone(ZoneInfo(m["exchangeTimezoneName"])).strftime("%H:%M") for x in valid)),flags=dict(flags))]
 except (URLError,TimeoutError,KeyError,IndexError,ValueError,TypeError,AssertionError) as e:
  return [symbol,dict(error=type(e).__name__,status=getattr(e,"code",None))]
with ThreadPoolExecutor(max_workers=3) as pool:
 vals=list(pool.map(lambda q:one(*q),[("GC=F","FUTURE"),("BZ=F","FUTURE"),("^GSPC","INDEX")]))
print(json.dumps(dict(vals),indent=2,sort_keys=True))
