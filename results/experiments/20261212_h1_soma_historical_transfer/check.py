from collections import Counter
from datetime import date, datetime, time, timedelta
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
from zoneinfo import ZoneInfo
import json
import sys

out = Path(sys.argv[1])
out.mkdir(exist_ok=True)
et = ZoneInfo("America/New_York")
utc = ZoneInfo("UTC")
from concurrent.futures import ThreadPoolExecutor
windows=[("2017-02-06","2017-02-10"),("2018-02-05","2018-02-09"),("2019-02-04","2019-02-08"),("2020-02-03","2020-02-07"),("2021-02-01","2021-02-05"),("2020-03-16","2020-03-20")]
def one(window):
    start,end=window
    url = "https://markets.newyorkfed.org/api/seclending/seclending/results/details/search.json?" + urlencode({"startDate": start, "endDate": end})
    with urlopen(url, timeout=10) as f:
        assert f.geturl() == url
        raw = f.read(1_000_001)
    assert len(raw) <= 1_000_000
    (out / (start + ".json")).write_bytes(raw)
    ops = json.loads(raw)["seclending"]["operations"]
    counts = Counter(o["operationDate"] for o in ops if o["operationType"] == "Securities Lending")
    startdate, enddate = map(date.fromisoformat, (start, end))
    expected = {str(startdate + timedelta(days=i)) for i in range((enddate-startdate).days+1)}
    assert all(o["operationDate"] in expected for o in ops)
    print(json.dumps({"start": start, "end": end, "sha256": sha256(raw).hexdigest(),
                      "absent": sorted(expected - counts.keys()), "types": dict(Counter(o["operationType"] for o in ops))}))
    for o in sorted(ops, key=lambda x:x["operationDate"]):
        day = date.fromisoformat(o["operationDate"])
        try:
            updated = datetime.fromisoformat(o["lastUpdated"])
        except (ValueError,TypeError):
            updated = None
        clock = (o["operationType"] == "Securities Lending" and o["auctionStatus"] == "Results"
                 and counts[str(day)] == 1 and o["releaseTime"] == "12:00" and o["closeTime"] == "12:15"
                 and updated is not None and updated.tzinfo is None and updated.date() == day
                 and time(12,15) <= updated.time() <= time(14))
        if not clock:
            print(json.dumps({"day":str(day), "reject":"clock or type", "release":o["releaseTime"], "updated":o["lastUpdated"]}))
            continue
        rows = o["details"]
        assert len({r["cusip"] for r in rows}) == len(rows)
        submitted = sum(r["parAmtSubmitted"] for r in rows)
        accepted = sum(r["parAmtAccepted"] for r in rows)
        assert submitted == o["totalParAmtSubmitted"] and accepted == o["totalParAmtAccepted"]
        assert all(0 <= r["parAmtAccepted"] <= r["parAmtSubmitted"] for r in rows)
        reject = submitted-accepted
        fees = [Decimal(str(r["weightedAverageRate"])) for r in rows if r["parAmtAccepted"]]
        maximum = max(fees)
        maximum_rejected = sum(r["parAmtSubmitted"]-r["parAmtAccepted"] for r in rows
                           if r["parAmtAccepted"] and Decimal(str(r["weightedAverageRate"])) == maximum)
        unknown = sum(r["parAmtSubmitted"] for r in rows if not r["parAmtAccepted"])
        fresh = datetime.combine(day, time(14), et).astimezone(utc)
        witness = datetime.combine(day, time(15), et).astimezone(utc)
        fixed = datetime.combine(day, time(18), utc)
        grid = lambda d: {d+timedelta(hours=i) for i in range(8)}
        print(json.dumps({"day": str(day), "lastUpdated": str(updated), "n": len(rows),
                          "fixed_early": sum(t<fresh for t in grid(fixed)),
                          "fixed_overlap": len(grid(fresh)&grid(fixed)),
                          "witness_overlap": len(grid(fresh)&grid(witness)),
                          "unfilled_pct": round(100*reject/submitted,4),
                          "max_fee_unfilled_pct": round(100*maximum_rejected/reject,4) if reject else None,
                          "unknown_fee_unfilled_pct": round(100*unknown/reject,4) if reject else None,
                          "guard_utc": datetime.combine(day, time(14), et).astimezone(utc).isoformat()}))

def safe(window):
    try:
        one(window)
    except Exception as e:
        print(json.dumps({"window":window,"error":type(e).__name__,"detail":str(e)[:100]}))

with ThreadPoolExecutor(max_workers=2) as pool:
    list(pool.map(safe,windows))
