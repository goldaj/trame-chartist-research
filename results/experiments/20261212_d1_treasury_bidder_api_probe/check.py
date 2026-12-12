from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode
from hashlib import sha256
import sys,json
legacy=len(sys.argv)>2 and sys.argv[2]=="legacy"
field="auction_date" if legacy else "comp_auction_close_date"
u="https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/"+("auctions_query" if legacy else "treasury_securities_auctions_v2")+"?"+urlencode({"filter":f"{field}:gte:2021-12-10,{field}:lte:2021-12-21","page[size]":100})
out=Path(sys.argv[1])
if out.is_file():
    raw=out.read_bytes()
else:
    with urlopen(u,timeout=12) as f:
        assert f.geturl()==u
        raw=f.read(300001)
assert len(raw)<=300000
Path(sys.argv[1]).write_bytes(raw)
p=json.loads(raw); rows=p["data"]
assert len(rows)<=100 and p["meta"]["total-count"]==len(rows)
assert all("2021-12-10"<=r[field]<="2021-12-21" for r in rows)
assert len({(r["cusip"],r[field]) for r in rows})==len(rows)
print(json.dumps({"sha":sha256(raw).hexdigest(),"n":len(rows),"days":sorted({r[field] for r in rows}),"fields":[k for k in p['meta']['labels'] if any(s in k for s in ("indirect","competitive","record","result","close","primary","bid_to","tender","accept"))]}))
for r in rows:
    if r["cusip"] in ("912796J42","912796R43") and r[field] in ("2021-12-13","2021-12-20"):
        print(json.dumps({k:v for k,v in r.items() if any(s in k for s in ("indirect","competitive","record","result","close","primary","bid_to","tender","accept","yield","comp_"))}))
if legacy:
    from collections import Counter
    g=("direct_bidder","indirect_bidder","primary_dealer")
    reconciled=sum(all(int(r[f"comp_{a}"])==sum(int(r[f"{k}_{a}"]) for k in g)
                       for a in ("accepted","tendered")) for r in rows)
    print(json.dumps({"issue_date_match":sum(r["record_date"]==r["issue_date"] for r in rows),
                      "competitive_closing":Counter(r["closing_time_comp"] for r in rows),"reconciled":reconciled}))
