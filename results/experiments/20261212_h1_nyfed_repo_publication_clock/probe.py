import json
from hashlib import sha256
from urllib.request import urlopen
from urllib.error import URLError, HTTPError
from datetime import date
from urllib.parse import urlencode

BASE="https://markets.newyorkfed.org/api/rp/results/search.json"
WINDOWS=(("2019-09-17","2019-09-20"),("2019-12-30","2019-12-31"),("2020-03-12","2020-03-13"))
def get(a,b):
    assert a<=b<"2022-01-01"
    with urlopen(BASE+"?"+urlencode({"startDate":a,"endDate":b}),timeout=7) as res:
        raw=res.read(1000001)
    if len(raw)>1000000:raise ValueError("size")
    ops=json.loads(raw)["repo"]["operations"]
    if any(not (a<=str(row.get("operationDate",""))<=b) for row in ops):
        raise ValueError("scope")
    rows=[]
    for row in ops:
        keys=("operationDate","operationType","operationId","operationMethod","settlementDate","maturityDate","closeTime","lastUpdated","term","totalAmtSubmitted","totalAmtAccepted","operationLimit")
        rows.append({k:row[k] for k in keys if k in row})
    return {"sha":sha256(raw).hexdigest(),"record_keys":sorted(set().union(*(row.keys() for row in ops))),"rows":rows}
if __name__=="__main__":
    for a,b in WINDOWS:
        try:
            print(a,b,json.dumps(get(a,b),sort_keys=True))
        except HTTPError as err:print(a,b,"HTTPError",err.code)
        except (URLError, ValueError,KeyError,TimeoutError) as err:print(a,b,type(err).__name__,str(err))
