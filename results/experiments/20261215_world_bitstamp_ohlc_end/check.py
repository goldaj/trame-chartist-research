from datetime import datetime,timezone
from urllib.request import urlopen,Request
from urllib.parse import urlencode
import json,time
t=int(datetime(2021,1,1,12,tzinfo=timezone.utc).timestamp())
out=[]
for d in (0,1,3599):
    u="https://www.bitstamp.net/api/v2/ohlc/btcusd/?"+urlencode({"end":t+d,"step":3600,"limit":1,"exclude_current_candle":"true"})
    try:
        with urlopen(Request(u,headers={'User-Agent':'TRAME Research audit'}),timeout=7) as f:
            a=json.load(f)['data']['ohlc']
        assert len(a)==1
        z=int(a[0]['timestamp'])
        assert t-86400<=z<t+86400
        out.append(dict(offset=d,returned_open_offset=z-t,nominal_close_minus_end=z+3600-t-d))
    except Exception as e:
        out.append(dict(offset=d,error=type(e).__name__,http=getattr(e,'code',None)))
    time.sleep(.5)
print(json.dumps(out,indent=2))
