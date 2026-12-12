from pathlib import Path
from decimal import Decimal
from hashlib import sha256
import sys,json
pins={"2020-07-16":"0e7a31316d35ab18a3e0306b9f2f1f22b1a695ff6550c7843844c298261a4f75","2021-06-01":"4ab239f1054ee5f442d31d81997801b6d744458ee99c2f61590449888253c3bd","2021-10-01":"d37bc47108e8995044c2ad23a93493218cefbf491c72d3e2a2c07e1bd1a43c8d"}
def n(x):
    return Decimal(str(x)) if x not in ("",None) else None
for d,h in pins.items():
    raw=(Path(sys.argv[1])/(d+".json")).read_bytes();assert sha256(raw).hexdigest()==h
    rows=json.loads(raw)["seclending"]["operations"][0]["details"]
    t=[(n(r["parAmtSubmitted"]),n(r["parAmtAccepted"]),n(r["weightedAverageRate"])) for r in rows]
    assert all(q is not None and a is not None and q>=a>=0 for q,a,p in t)
    maxr=max(p for q,a,p in t if a>0 and p is not None)
    rejected=sum(q-a for q,a,p in t)
    overlap=sum(q-a for q,a,p in t if a>0 and p==maxr)
    unknown=sum(q-a for q,a,p in t if a==0 or p is None)
    pmax=sum(a>0 and p==maxr for q,a,p in t)
    print(json.dumps(dict(date=d,top_fee_issues=pmax,rejected_issues=sum(q>a for q,a,p in t),
        strict_overlap=float(overlap/rejected) if rejected else None,
        possible_overlap=float((overlap+unknown)/rejected) if rejected else None),sort_keys=True))
