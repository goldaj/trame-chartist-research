"""Count EBP archive coverage from CDX metadata only."""
import json
from urllib.parse import urlencode
from urllib.request import urlopen
BASE="https://www.federalreserve.gov"
PATHS=("/econresdata/notes/feds-notes/2016/files/ebp_csv.csv",
       "/econres/notes/feds-notes/ebp_csv.csv")
if __name__=="__main__":
    for path in PATHS:
        q=urlencode(dict(url=BASE+path,from_="2017",to="2021",output="json",
                    fl="timestamp,statuscode,digest",filter="statuscode:200")).replace("from_=","from=")
        with urlopen("https://web.archive.org/cdx/search/cdx?"+q,timeout=15) as f:
            rows=json.load(f)
        assert not rows or rows[0]==["timestamp","statuscode","digest"]
        dedup=sorted({(t,d) for t,status,d in rows[1:] if status=="200"})
        print(path,len(rows[1:]),len(dedup),len({t[:6] for t,d in dedup}),len({d for _,d in dedup}))
        print([t for t,_ in dedup])
