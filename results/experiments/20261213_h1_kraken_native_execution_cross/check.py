import json,subprocess,tempfile
from collections import Counter
from datetime import datetime
from pathlib import Path
url="https://futures.kraken.com/api/history/v3/market/PI_XBTUSD/executions"
with tempfile.TemporaryDirectory() as work:
    for clock in ("00:00","23:55"):
        t=int(datetime.fromisoformat(f"2021-07-01T{clock}:00+00:00").timestamp())*1000
        target=Path(work)/"raw.json"
        args=["curl","-sS","--max-time","12","--max-filesize","262144","--get",url,
              "--data-urlencode",f"since={t}","--data-urlencode",f"before={t+1000}",
              "--data-urlencode","sort=asc","--data-urlencode","count=500",
              "-o",str(target),"-w","%{http_code}"]
        call=subprocess.run(args,capture_output=True,text=True)
        agg=dict(clock=clock,http=call.stdout.strip(),code=call.returncode)
        if not call.returncode and call.stdout=="200":
            b=json.loads(target.read_bytes())
            rows=b["elements"]
            assert len(rows)==b["len"]
            w=[z["timestamp"] for z in rows]
            assert all(t<=p<t+1000 for p in w)
            e=[z["event"]["Execution"]["execution"] for z in rows]
            maker=[(z.get("makerOrder") or {}).get("direction") for z in e]
            taker=[(z.get("takerOrder") or {}).get("direction") for z in e]
            times=[z.get("timestamp") for z in e]
            agg.update(events=len(rows),unique=len({z["uid"] for z in rows}),
                distinct_ms=len(set(w)),nonmonotone=sum(p>q for p,q in zip(w,w[1:])),
                continuation=bool(b.get("continuationToken")),
                timestamp_equal=sum(a==b for a,b in zip(w,times)),
                valid_opposite_roles=sum({a,b}=={"Buy","Sell"} for a,b in zip(maker,taker)),
                taker_sides=Counter(taker),usd_field=sum(z.get("usdValue") is not None for z in e))
        print(json.dumps(agg),flush=True)
