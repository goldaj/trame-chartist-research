"""Check selected annual summary rows against separately requested detail snapshots."""
import json,sys
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode
R=Path("experiments-local/world_soma_summary_clock")
URL="https://markets.newyorkfed.org/api/seclending/all/results/details/search.json"
dates=("2016-08-12","2019-08-29","2021-04-13")
KEYS=("operationId","operationDate","releaseTime","closeTime","lastUpdated","totalParAmtSubmitted","totalParAmtAccepted")
def run(cache):
    cache.mkdir(parents=True,exist_ok=True)
    m=json.loads((R/"a.json").read_text());out={}
    for s in dates:
        prev=(R/"source"/(s[:4]+".json")).read_bytes()
        assert sha256(prev).hexdigest()==m[s[:4]]["sha256"]
        u=URL+"?"+urlencode({"startDate":s,"endDate":s})
        f=cache/(s+".json")
        if not f.exists():
            with urlopen(u,timeout=6) as a:r=a.read(2_000_001)
            assert len(r)<=2_000_000
            f.write_bytes(r)
        def collection(raw):
            data=json.loads(raw)["seclending"]["operations"]
            return {a["operationId"]:a for a in data if a.get("operationDate")==s and a.get("operationType")=="Securities Lending" and a.get("auctionStatus")=="Results"}
        b=f.read_bytes(); annual=collection(prev); detail=collection(b); delta={}
        for key in annual.keys()&detail.keys():
            diff=[k for k in KEYS if annual[key].get(k)!=detail[key].get(k)]
            if diff:delta[key]=diff
        out[s]=dict(annual_operations=len(annual),daily_operations=len(detail),
             unmatched_operations_count=len(annual.keys()^detail.keys()),different_fields=delta,compared_fields=list(KEYS),
             source=u,sha256=sha256(b).hexdigest())
    return out
if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
