from urllib.request import urlopen
from urllib.parse import urlencode
from pathlib import Path
from hashlib import sha256
from decimal import Decimal as D
from datetime import date,time,datetime
from zoneinfo import ZoneInfo
from concurrent.futures import ThreadPoolExecutor
import json,sys
out=Path(sys.argv[1]);out.mkdir(exist_ok=True)
kinds=("tgcr","bgcr","sofr")
def collect(k):
    u=f"https://markets.newyorkfed.org/api/rates/secured/{k}/search.json?"+urlencode({"startDate":"2019-09-13","endDate":"2019-09-19"})
    with urlopen(u,timeout=10) as f:
        assert f.geturl()==u
        raw=f.read(100001)
    assert len(raw)<=100000
    (out/(k+".json")).write_bytes(raw)
    rows=json.loads(raw,parse_float=D)["refRates"]
    assert all(r["type"].lower()==k for r in rows)
    panel={x["effectiveDate"]:x for x in rows}
    assert len(rows)==len(panel)==5
    return panel,sha256(raw).hexdigest()
with ThreadPoolExecutor(max_workers=2) as pool:
    x=dict(zip(kinds,pool.map(collect,kinds)))
dates=sorted(x["sofr"][0])
assert all(set(p)==set(dates) for p,h in x.values())
print({k:h for k,(p,h) in x.items()})
print({k:sorted(next(iter(p.values())).keys()) for k,(p,h) in x.items()})
for day in dates:
    data=[x[k][0][day] for k in kinds]
    med=[r["percentRate"] for r in data]
    tail=[r["percentPercentile99"] for r in data]
    print(day,med,tail,[(r.get("revisionIndicator"),r.get("footnoteId")) for r in data])
