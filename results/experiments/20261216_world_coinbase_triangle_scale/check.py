from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path
from statistics import median, quantiles
from math import isfinite, log
from urllib.request import urlopen, Request
from urllib.parse import urlencode
import json

root = Path("world_coinbase_triangle_scale")
root.mkdir(exist_ok=True)
pairs = ("ETH-BTC", "ETH-USD", "BTC-USD")
out = {}
for d in ("2020-03-09", "2021-08-02"):
    lo = datetime.fromisoformat(d).replace(tzinfo=timezone.utc)
    hi = lo + timedelta(days=7)
    start, stop = int(lo.timestamp()), int(hi.timestamp())
    table, values = {}, {}
    for pair in pairs:
        url = f"https://api.exchange.coinbase.com/products/{pair}/candles?" + urlencode(
            dict(start=lo.isoformat(), end=hi.isoformat(), granularity=3600))
        file = root / f"{pair}_{d}.json"
        try:
            if file.exists():
                raw = file.read_bytes()
            else:
                with urlopen(Request(url, headers={"User-Agent":"TRAME-historical-research/1"}),
                             timeout=6) as response:
                    assert response.status == 200 and response.geturl() == url
                    raw = response.read(200_001)
            assert len(raw) <= 200_000
            rows = json.loads(raw)
            assert isinstance(rows,list)
            items = {}
            excluded = 0
            for row in rows:
                assert len(row) == 6
                t, low, high, o, c, volume = row
                assert isinstance(t,int) and t%3600 == 0
                if not start <= t < stop:
                    excluded += 1
                    continue
                assert t not in items and all(isfinite(x) for x in row[1:])
                assert 0 < low <= min(o,c) and max(o,c) <= high and volume >= 0
                items[t] = c
            file.write_bytes(raw)
            values[pair] = items
            table[pair] = dict(sha256=sha256(raw).hexdigest(), valid=len(items),
                excluded=excluded)
        except Exception as exc:
            table[pair] = dict(error=type(exc).__name__,status=getattr(exc,"code",None))
    if len(values)==3:
        a,b,c = (values[p] for p in pairs)
        common = set(a)&set(b)&set(c)
        direct = {t:log(a[t]) for t in common}
        implied = {t:log(b[t])-log(c[t]) for t in common}
        delayed = {t:log(b[t])-log(c[t-3600]) for t in common if t-3600 in c}
        errors = [1e4*abs(direct[t]-implied[t]) for t in common]
        table["triangle"] = dict(n=len(common), median_abs_bps=median(errors),
            p90_abs_bps=quantiles(errors,n=10,method="inclusive")[-1], max_abs_bps=max(errors))
        for h in (1,3,6,12,24):
            step = 3600*h
            eligible = [t for t in delayed if t-step in delayed]
            def sgn(delta):
                return int(delta>1e-12)-int(delta< -1e-12)
            native=[sgn(direct[t]-direct[t-step]) for t in eligible]
            cur=[sgn(implied[t]-implied[t-step]) for t in eligible]
            control=[sgn(delayed[t]-delayed[t-step]) for t in eligible]
            table["triangle"][f"H{h}"] = dict(n=len(eligible),
                disagree=sum(a!=b for a,b in zip(native,cur)),
                delayed_disagree=sum(a!=b for a,b in zip(native,control)))
    out[d] = table
print(json.dumps(out, indent=2))
