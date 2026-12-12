from pathlib import Path
from datetime import datetime,timezone
from urllib.request import urlopen
from urllib.error import URLError
from urllib.parse import urlencode
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from decimal import Decimal as D
from collections import Counter
import json,sys
out=Path(sys.argv[1]);out.mkdir(exist_ok=True)
utc=lambda s:int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
lo=utc("2021-12-13");hi=utc("2021-12-16");h=3600
pairs=("usdcusd","usdtusd")
def get(k):
    u=f"https://www.bitstamp.net/api/v2/ohlc/{k}/?"+urlencode({"step":h,"limit":73,"start":lo,"end":hi-1})
    try:
        with urlopen(u,timeout=10) as f:
            raw=f.read(100001)
        assert len(raw)<=100000
        p=json.loads(raw);o=p["data"];series=o["ohlc"]
        assert o["pair"].lower().replace("/","")==k,("pair",o["pair"])
        assert all(lo-h<=int(r["timestamp"])<hi and int(r["timestamp"])%h==0 for r in series),("range",min(r["timestamp"] for r in series),max(r["timestamp"] for r in series),len(series))
        assert len({int(r["timestamp"]) for r in series})==len(series)<=73
        (out/(k+".json")).write_bytes(raw)
        x={int(r["timestamp"])+h:D(r["close"]) for r in series if lo<=int(r["timestamp"])<hi and D(r["volume"])>0}
        return k,dict(n=len(series),dropped_leading=sum(int(r['timestamp'])<lo for r in series),positive=len(x),sha=sha256(raw).hexdigest()),x
    except (URLError,KeyError,AssertionError) as e:
        return k,dict(error=type(e).__name__,status=getattr(e,"code",None),reason=str(e)[:100]),{}
with ThreadPoolExecutor(max_workers=2) as pool:
    result=list(pool.map(get,pairs))
m={k:q for k,q,x in result}; a,b=(x for k,q,x in result)
common=set(a)&set(b)
band=lambda x:((x>D("1.0005"))-(x<D(".9995")))
summary=Counter()
for t in common:
    u,v=band(a[t]),band(b[t])
    summary["direct_agree"]+=u==v
    summary["direct_disagree"]+=u!=v
    summary["synthetic_differs_from_usdc_usd"]+=band(a[t]/b[t])!=u
    summary["beyond_tolerance_reconstructed"]+=band(a[t]/b[t])!=0
print(json.dumps(dict(metadata=m,common=len(common),summary=summary),sort_keys=True))
