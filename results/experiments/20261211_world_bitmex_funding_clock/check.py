from urllib.request import urlopen, Request
from urllib.parse import urlencode
from datetime import datetime, timedelta, timezone
from collections import Counter
import json, hashlib, sys
from pathlib import Path
DATES=('2017-03-06','2017-04-17','2018-06-04','2019-06-03','2020-06-01','2021-11-01')
def query(d):
    a=datetime.fromisoformat(d).replace(tzinfo=timezone.utc)
    b=a+timedelta(days=7)
    assert b.year<2022
    params=dict(symbol='XBTUSD',startTime=a.isoformat(),endTime=b.isoformat(),count=50,reverse='false')
    for host in ('www.bitmex.com',):
        url=f'https://{host}/api/v1/funding?'+urlencode(params)
        try:
            with urlopen(Request(url,headers={'Accept':'application/json'}),timeout=7) as f:
                assert f.geturl()==url
                raw = f.read(50001)
            assert len(raw)<=50000
            v=json.loads(raw); assert isinstance(v,list)
            t=[datetime.fromisoformat(p['timestamp'].replace('Z','+00:00')) for p in v]
            assert t==sorted(set(t)); assert all(a<=i<=b for i in t)
            assert all(p['symbol']=='XBTUSD' for p in v)
            if len(sys.argv)>1:
                dst=Path(sys.argv[1]);dst.mkdir(exist_ok=True,parents=True);(dst/(d+'.json')).write_bytes(raw)
            return d,dict(n=len(t),timestamps=dict(Counter(i.strftime('%H:%M') for i in t)),intervals=dict(Counter(p['fundingInterval'][11:16] for p in v)),sha256=hashlib.sha256(raw).hexdigest())
        except Exception as e:
            return d,dict(error=type(e).__name__,status=getattr(e,'code',None))
for d in DATES:
    a,b=query(d)
    print(a,json.dumps(b),flush=True)
