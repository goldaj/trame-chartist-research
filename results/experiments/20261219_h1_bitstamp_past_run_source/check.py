from datetime import datetime, timezone
from decimal import Decimal
from hashlib import sha256
import json
import subprocess
from urllib.parse import urlencode

for day in ("2017-05-10","2018-05-10"):
    base = int(datetime.fromisoformat(day).replace(tzinfo=timezone.utc).timestamp())
    url = "https://www.bitstamp.net/api/v2/ohlc/btcusd/?" + urlencode({"step":60,"limit":480,"start":base,"end":base+479*60})
    r = subprocess.run(["curl","-sS","--max-time","12","-w","\n%{http_code}",url],capture_output=True,check=False)
    payload,sep,http = r.stdout.rpartition(b"\n")
    row={"day":day,"curl":r.returncode,"http":http.decode(errors="replace") if sep else None}
    if r.returncode==0 and http==b"200":
        try:
            d=json.loads(payload)["data"]
            bars=d["ohlc"]
            ts=[int(c["timestamp"]) for c in bars]
            expected=set(range(base,base+480*60,60))
            good=zero=0
            for c in bars:
                o,h,l,x,v=(Decimal(c[k]) for k in ("open","high","low","close","volume"))
                good+=int(all(y.is_finite() for y in (o,h,l,x,v)) and l>0 and l<=min(o,x) and max(o,x)<=h and v>=0)
                zero+=int(v==0)
            row.update(pair_ok=d.get("pair")=="BTC/USD",rows=len(bars),duplicate=len(ts)-len(set(ts)),missing=len(expected-set(ts)),outside=len(set(ts)-expected),ordered=ts==sorted(ts),coherent=good,zero_volume=zero,sha256=sha256(payload).hexdigest())
        except Exception as e:
            row["schema_error"]=type(e).__name__
    print(json.dumps(row,sort_keys=True))
