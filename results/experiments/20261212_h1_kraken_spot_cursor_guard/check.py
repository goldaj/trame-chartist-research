from datetime import datetime,timezone
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from collections import Counter
import json
from urllib.parse import urlencode
from urllib.request import urlopen
from urllib.error import HTTPError,URLError
start=int(datetime(2021,11,3,14,55,tzinfo=timezone.utc).timestamp())
end=start+3600
base="https://api.kraken.com/0/public/Trades"

def page(since):
    url=base+"?"+urlencode(dict(pair="XBTUSD",since=str(since),count="100"))
    with urlopen(url,timeout=12) as res:
        raw=res.read(100_001)
    if len(raw)>100_000: raise ValueError("payload too large")
    doc=json.loads(raw,parse_float=Decimal)
    if doc.get("error"):raise ValueError("API error: "+str(doc["error"]))
    data=doc["result"];a=data["XXBTZUSD"]
    if not a or len(a)>100:raise ValueError("unexpected page size")
    if any(len(x)!=7 for x in a):raise ValueError("schema differs")
    t=[Decimal(row[2]) for row in a]
    if not all(start<=v<end for v in t):raise ValueError("timestamps outside preselected window")
    ids=[x[6] for x in a]
    if t!=sorted(t) or ids!=sorted(set(ids)):
        raise ValueError("unsorted or duplicate IDs within returned window")
    if any(row[3] not in ("b","s") or Decimal(row[0])<=0 or Decimal(row[1])<=0 for row in a):
        raise ValueError("row validation")
    cur=int(data["last"])
    if cur<=since or not start*10**9<=cur<end*10**9:
        raise ValueError("cursor outside declared window or stalled")
    out=dict(n=len(a),offset_min_s=str(t[0]-start),offset_max_s=str(t[-1]-start),
             cursor_delta_ns=str(cur-t[-1]*10**9),counts=Counter(row[3] for row in a),
             unique_dates=len(set(t)),sha256=sha256(raw).hexdigest())
    return out,cur,ids,t

if __name__=="__main__":
    try:
        p,c,i,t=page(start*10**9)
        print(json.dumps({"page1":p}),flush=True)
        q,d,j,u=page(c)
        print(json.dumps({"page2":q,"duplicates_cross":len(set(i)&set(j)),
            "ordered_cross_time":t[-1]<=u[0],"last_first_id_difference":j[0]-i[-1],
            "cross_time_s":str(u[0]-t[-1])}),flush=True)
    except HTTPError as e:
        print("HTTP",e.code)
    except (ValueError, KeyError, TimeoutError, URLError) as e:
        print(type(e).__name__,e)
