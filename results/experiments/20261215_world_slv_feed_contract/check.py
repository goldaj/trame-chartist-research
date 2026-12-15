from datetime import datetime, date,timezone
from zoneinfo import ZoneInfo
from pathlib import Path
from urllib.request import urlopen
from urllib.error import URLError, HTTPError
from urllib.parse import urlencode
from hashlib import sha256
import json,socket,sys
def stamp(x):
    return int(datetime.fromisoformat(x).replace(tzinfo=timezone.utc).timestamp())
a,b=stamp('2020-07-27'),stamp('2020-08-22')
u='https://query1.finance.yahoo.com/v8/finance/chart/SLV?'+urlencode(dict(period1=a,period2=b,interval='1d',events='history',includeAdjustedClose='false'))
p=Path(sys.argv[1])
def main():
    if not p.exists():
        try:
            with urlopen(u,timeout=8) as r: v=r.read(80001)
        except (URLError,TimeoutError) as e:
            if isinstance(e,HTTPError): return dict(qualified=False,reason='http',code=e.code)
            err=getattr(e,'reason',e)
            return dict(qualified=False,reason=type(err).__name__,timeout=isinstance(err,socket.timeout))
        assert len(v)<=80000
        p.write_bytes(v)
    v=p.read_bytes()
    obj=json.loads(v)['chart']; assert obj['error'] is None and len(obj['result'])==1
    r=obj['result'][0];m=r['meta']
    assert all(m[k]==x for k,x in [('symbol','SLV'),('currency','USD'),('exchangeName','PCX'),('exchangeTimezoneName','America/New_York')])
    us=ZoneInfo('America/New_York');t=r['timestamp'];q=r['indicators']['quote'][0]
    assert t==sorted(set(t)) and all(a<=y<b for y in t)
    count=[0,0]
    for i,x in enumerate(t):
        k=datetime.fromtimestamp(x,us).date()
        vals=[q[n][i] for n in ('open','close','low','high','volume')]
        if any(z is None for z in vals):continue
        op,cl,lo,hi,vol=vals
        if vol>0 and 0<lo<=min(op,cl)<=max(op,cl)<=hi:
            count[k>=date(2020,8,10)]+=1
    return dict(observed=len(t),qualified=sum(count),by_era=count,sha256=sha256(v).hexdigest())
print(json.dumps(main(),indent=2))
