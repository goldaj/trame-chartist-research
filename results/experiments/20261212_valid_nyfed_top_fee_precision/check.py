from decimal import Decimal as D
from datetime import datetime,time
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,sys

PIN = {"2021-06-01": "66774be87c00996f06c69cfb1a5a09aac236961e53bf401bb70492afc3e6344e",
       "2021-10-04": "467bdf9064118b67bc4e589f0f23e1e3f4d30914eac0268203b3a8424acc32bb"}

for key, expected in PIN.items():
    raw = (Path(sys.argv[1]) / (key+".json")).read_bytes()
    assert sha256(raw).hexdigest()==expected
    ops=json.loads(raw)["seclending"]["operations"]
    counts=Counter(o["operationDate"] for o in ops if o["operationType"]=="Securities Lending")
    for o in ops:
        day=o["operationDate"]; update=datetime.fromisoformat(o["lastUpdated"])
        if not (o["operationType"]=="Securities Lending" and counts[day]==1 and o["auctionStatus"]=="Results"
                and o["releaseTime"]=="12:00" and o["closeTime"]=="12:15" and str(update.date())==day
                and update.tzinfo is None and time(12,15)<=update.time()<=time(14)):
            continue
        rows=[(D(str(r["weightedAverageRate"]))*100,r["parAmtSubmitted"]-r["parAmtAccepted"])
              for r in o["details"] if r["parAmtAccepted"]]
        unfilled=sum(r["parAmtSubmitted"]-r["parAmtAccepted"] for r in o["details"])
        if unfilled==0: continue
        top=max(q for q,r in rows); vals=[]
        for tolerance in map(D,("0","0.1","0.5")):
            selected=[r for q,r in rows if top-q<=tolerance]
            vals.append((len(selected),sum(selected),2*sum(selected)>=unfilled))
        print(day,[(n, round(100*r/unfilled,4),majority) for n,r,majority in vals])
