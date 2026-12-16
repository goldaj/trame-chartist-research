from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path
from statistics import median
from math import isfinite, log
from urllib.request import urlopen, Request
from urllib.parse import urlencode
import json

root = Path("world_coinbase_eth_gaps")
root.mkdir(exist_ok=True)
pairs = ("ETH-BTC", "ETH-USD", "BTC-USD")
out = {}
for d in ("2019-11-13", "2019-11-25"):
    lo = datetime.fromisoformat(d).replace(tzinfo=timezone.utc)
    hi = lo + timedelta(days=1)
    start, stop = int(lo.timestamp()), int(hi.timestamp())
    gap = {start+7200, start+10800}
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
                excluded=excluded, covered_binance_gaps=len(gap&items.keys()))
        except Exception as exc:
            table[pair] = dict(error=type(exc).__name__,status=getattr(exc,"code",None))
    if len(values)==3:
        a,b,c = (values[p] for p in pairs)
        common = set(a)&set(b)&set(c)
        errors = [1e4*(log(b[t])-log(a[t])-log(c[t])) for t in common]
        table["triangle"] = dict(n=len(common), covered_binance_gaps=len(gap&common),
            median_abs_bps=median(map(abs,errors)) if errors else None,
            max_abs_bps=max(map(abs,errors), default=None))
    out[d] = table
print(json.dumps(out, indent=2))
