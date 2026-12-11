from urllib.request import urlopen
from decimal import Decimal
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import json, hashlib, sys
from pathlib import Path
DATES=('2021-08-02','2021-09-01','2021-10-01','2021-10-31','2021-11-01','2021-12-01','2021-12-31')
def query(d):
    a=int(datetime.fromisoformat(d).replace(tzinfo=timezone.utc).timestamp())
    b=min(a+(1 if d=="2021-10-31" else 30)*86400,1640991600)
    assert b<1640995200
    url=f'https://futures.kraken.com/api/charts/v1/analytics/PI_XBTUSD/future-basis?since={a}&to={b}&interval=3600'
    try:
        with urlopen(url,timeout=12) as f:
            assert f.geturl()==url
            raw=f.read(125001)
        assert len(raw)<=125000
        q=json.loads(raw)['result']; t=q['timestamp']; v=q['data']['basis']
        assert not q.get('more') and len(t)==len(v) and t==sorted(set(t))
        assert all(a<=i<=b and i%3600==0 for i in t)
        n=sum(i<b and j is not None and Decimal(j).is_finite() for i,j in zip(t,v))
        if len(sys.argv)>1:
            dst=Path(sys.argv[1]);dst.mkdir(exist_ok=True,parents=True)
            (dst/(d+'.json')).write_bytes(raw)
        return d,dict(n=n,expected=(b-a)//3600,endpoint_included=b in t,sha256=hashlib.sha256(raw).hexdigest())
    except Exception as e:
        return d,dict(error=type(e).__name__,status=getattr(e,'code',None),reason=type(getattr(e,'reason',None)).__name__)
with ThreadPoolExecutor(max_workers=2) as pool:
    print(json.dumps(dict(pool.map(query,DATES)),indent=2))
