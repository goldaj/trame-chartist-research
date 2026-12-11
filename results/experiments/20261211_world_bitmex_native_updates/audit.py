from urllib.request import urlopen,Request
import gzip,io
from urllib.parse import urlencode
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone,timedelta
from collections import Counter
import json,sys,hashlib
from pathlib import Path
DATES=('2019-06-01','2021-11-01')
def query(job):
    d,m=job
    base=datetime.fromisoformat(d).replace(tzinfo=timezone.utc)
    a=base+timedelta(minutes=m)
    assert a.year<2022
    params=dict(from_=d,filters=json.dumps([{"channel":c,"symbols":["XBTUSD"]} for c in ("instrument","funding")],separators=(",",":")),offset=m)
    params["from"]=params.pop("from_")
    url="https://api.tardis.dev/v1/data-feeds/bitmex?"+urlencode(params)
    try:
        with urlopen(Request(url,headers={"Accept-Encoding":"gzip"}),timeout=7) as f:
            assert f.geturl()==url
            raw=f.read(250001)
            enc=f.headers.get("Content-Encoding","")
        assert len(raw)<=250000
        if enc=="gzip":
            with gzip.GzipFile(fileobj=io.BytesIO(raw)) as g:raw=g.read(1000001)
        assert len(raw)<=1000000
        counts=Counter()
        for line in raw.splitlines():
            if not line.strip():continue
            ts,j=line.split(b" ",1)
            t=datetime.fromisoformat(ts.decode().replace("Z","+00:00"))
            assert a<=t<a+timedelta(minutes=1)
            x=json.loads(j)
            for item in x.get("data",[]):
                if item.get("symbol")!="XBTUSD":continue
                kind=x.get("table")
                if kind not in ("instrument","funding"):continue
                counts[kind]+=1
                for field in ("fundingRate","fundingTimestamp","indicativeFundingRate","timestamp"):
                    counts[kind+":"+field]+=field in item
                counts[kind+":rate_and_due"]+=all(field in item for field in ("fundingRate","fundingTimestamp"))
        if len(sys.argv)>1:
            dst=Path(sys.argv[1]);dst.mkdir(exist_ok=True,parents=True);(dst/f"{d}-{m}.ndjson").write_bytes(raw)
        return d,m,dict(counts),hashlib.sha256(raw).hexdigest()
    except Exception as e:
        return d,m,{"error":type(e).__name__,"code":getattr(e,"code",None)},None
with ThreadPoolExecutor(max_workers=2) as p:
    for row in p.map(query,[(d,m) for d in DATES for m in (240,720,1200)]):print(json.dumps(row),flush=True)
