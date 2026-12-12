from pathlib import Path
from urllib.request import urlopen
from urllib.error import URLError
from urllib.parse import urlencode
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from decimal import Decimal as D
from datetime import datetime
import json,sys
out=Path(sys.argv[1]);out.mkdir(exist_ok=True)
def get(window):
    start,end=window
    u="https://community-api.coinmetrics.io/v4/timeseries/asset-metrics?"+urlencode({"assets":"usdc,usdt","metrics":"SplyCur","frequency":"1d","start_time":start,"end_time":end,"page_size":50})
    try:
        with urlopen(u,timeout=10) as f:
            raw=f.read(100001)
        assert len(raw)<=100000
        data=json.loads(raw);rows=data["data"];assert not data.get("next_page_token")
        assert all(start<=r["time"][:10]<=end and r["asset"] in ("usdc","usdt") for r in rows)
        assert len({(r["asset"],r["time"]) for r in rows})==len(rows)
        (out/(start+".json")).write_bytes(raw)
        digest=sha256(raw).hexdigest(); summary={}
        for coin in ("usdc","usdt"):
            c=sorted([r for r in rows if r["asset"]==coin],key=lambda r:r["time"])
            good=[r for r in c if r.get("SplyCur") is not None]
            summary[coin]=dict(rows=len(c),valid=len(good),distinct_hours=sorted({datetime.fromisoformat(r["time"].replace("Z","+00:00")).hour for r in c}),
               relative_change_pct=round(float(100*(D(good[-1]["SplyCur"])/D(good[0]["SplyCur"])-1)),5) if len(good)>1 else None)
        return dict(start=start,sha=digest,summary=summary)
    except URLError as e:
        return dict(start=start,error=type(e).__name__,status=getattr(e,"code",None))
with ThreadPoolExecutor(max_workers=2) as pool:
    print(json.dumps(list(pool.map(get,[("2020-03-09","2020-03-16"),("2021-12-13","2021-12-20")])),sort_keys=True))
