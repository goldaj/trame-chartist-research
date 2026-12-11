"""One-request public Coinbase spot BTC/USD daily clock probe (no reserved timestamps)."""
import datetime as dt, hashlib, json, urllib.parse, urllib.request
from urllib.error import URLError, HTTPError

a=dt.date(2020,1,1);b=dt.date(2020,1,8)
u="https://api.exchange.coinbase.com/products/BTC-USD/candles?"+urllib.parse.urlencode(dict(start=str(a)+"T00:00:00Z",end=str(b)+"T00:00:00Z",granularity=86400))
try:
    with urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"TRAME-research-source-check"}),timeout=10) as f:
        z=f.read(20000)
    out=json.loads(z)
    lo,hi=int(dt.datetime.combine(a,dt.time(),dt.timezone.utc).timestamp()),int(dt.datetime.combine(b,dt.time(),dt.timezone.utc).timestamp())
    assert hi<1640995200 and isinstance(out,list) and all(len(r)==6 for r in out)
    assert all(r[0]<1640995200 for r in out)
    t=[r[0] for r in out if lo<=r[0]<hi]
    print(json.dumps(dict(status="ok",lo=str(a),hi=str(b),sha256=hashlib.sha256(z).hexdigest(),returned=len(out),in_bounds=len(t),distinct=len(set(t)),utc_aligned=all(x%86400==0 for x in t),daily_missing=(b-a).days-len(set(t)),logical_fields="time,low,high,open,close,volume"),sort_keys=True))
except (URLError,TimeoutError) as e:
    print(json.dumps(dict(status="unavailable",error=type(e).__name__,http=getattr(e,"code",None),reason=str(getattr(e,"reason",e))),sort_keys=True))
