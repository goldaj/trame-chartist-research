from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import sys,json
P=Path(sys.argv[1]);P.mkdir(exist_ok=True)
days=["2020-07-16","2021-06-01","2021-10-01"]
def get(d):
    u="https://markets.newyorkfed.org/api/seclending/seclending/results/details/search.json?"+urlencode({"startDate":d,"endDate":d})
    try:
        with urlopen(u,timeout=10) as f:
            assert f.geturl()==u
            raw=f.read(250001)
        assert len(raw)<=250000
        s=json.loads(raw)
        assert isinstance(s,dict)
        (P/(d+".json")).write_bytes(raw)
        o=s["seclending"]["operations"]
        assert len(o)==1 and o[0]["operationDate"]==d and o[0]["operationType"]=="Securities Lending"
        x=o[0];ds=x["details"];n=lambda a:float(a) if a not in ("",None) else 0
        assert len({r["cusip"] for r in ds})==len(ds)
        a=sum(n(r["parAmtAccepted"]) for r in ds);s=sum(n(r["parAmtSubmitted"]) for r in ds)
        w=sum(n(r["parAmtAccepted"])*n(r["weightedAverageRate"]) for r in ds)
        return d,dict(n=len(ds),release=x["releaseTime"],close=x["closeTime"],updated=x["lastUpdated"],
            fill=a/s,weighted_fee=w/a,max_fee=max(n(r["weightedAverageRate"]) for r in ds),
            below=sum(n(r["parAmtAccepted"])<n(r["parAmtSubmitted"]) for r in ds),sha=sha256(raw).hexdigest())
    except Exception as e:
        return d,dict(error=type(e).__name__,status=getattr(e,"code",None))
with ThreadPoolExecutor(max_workers=2) as pool:
    result=dict(pool.map(get,days))
print(json.dumps(result,sort_keys=True))
