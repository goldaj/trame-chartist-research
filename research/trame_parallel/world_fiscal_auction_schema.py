"""Look for historical timestamps in two official Fiscal Data auction datasets."""
import json,re
from urllib.request import urlopen,Request
from urllib.parse import urlencode

base="https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/"
def check(route,field):
    # Filter server-side and assert that every returned row is pinned to 2018-02-07.
    u=base+route+"?"+urlencode({"filter":field+":eq:2018-02-07","page[size]":10})
    with urlopen(Request(u,headers={"Accept":"application/json"}),timeout=10) as f:
        b=f.read(1_000_001)
    assert len(b)<=1_000_000
    o=json.loads(b); rows=o["data"]; meta=o["meta"]; fields=meta["dataTypes"]
    assert all(r[field]=="2018-02-07" for r in rows)
    keep={k:v for k,v in fields.items() if re.search(r'date|time|publish|release',k,re.I)}
    return {"date_keys":keep,"types":sorted(set(fields.values())),"fields":len(fields),"rows":len(rows),"record_dates":sorted({r.get("record_date") or "" for r in rows})}
if __name__=="__main__":
    for r,f in (("auctions_query","auction_date"),("treasury_securities_auctions_v2","comp_auction_close_date")):
        print(json.dumps({r:check(r,f)},sort_keys=True),flush=True)
