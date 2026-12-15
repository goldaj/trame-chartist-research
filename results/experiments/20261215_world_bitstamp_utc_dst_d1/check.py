from datetime import datetime,timezone
from urllib.request import urlopen,Request
from urllib.parse import urlencode
from decimal import Decimal
import json,time
from zoneinfo import ZoneInfo
t=int(datetime(2021,3,14,0,tzinfo=timezone.utc).timestamp())
def load(step,limit):
    u="https://www.bitstamp.net/api/v2/ohlc/btcusd/?"+urlencode({"end":t+86399,"step":step,"limit":limit,"exclude_current_candle":"true"})
    with urlopen(Request(u,headers={'User-Agent':'TRAME Research audit'}),timeout=7) as f:
        rows=json.load(f)['data']['ohlc']
    d=sorted(rows,key=lambda a:int(a['timestamp']))
    assert all(t<=int(x['timestamp'])<t+86400 for x in d)
    return d
def calc():
    h=load(86400,1)
    time.sleep(1)
    m=load(3600,24)
    exact=len(h)==1 and int(h[0]['timestamp'])==t and [int(x['timestamp']) for x in m]==list(range(t,t+86400,3600))
    local=[datetime(2021,3,j,tzinfo=ZoneInfo('America/New_York')).astimezone(timezone.utc) for j in (14,15)]
    out=dict(n_d1=len(h),n_h1=len(m),exact_open_window=exact,utc_window_hours=24,
             new_york_window_hours=(local[1]-local[0]).total_seconds()/3600,
             local_midnights_utc=[x.isoformat() for x in local])
    if exact:
        agg=dict(open=Decimal(m[0]['open']),close=Decimal(m[-1]['close']),
                 high=max(Decimal(x['high']) for x in m),low=min(Decimal(x['low']) for x in m),
                 volume=sum(Decimal(x['volume']) for x in m))
        out['field_matches']={k:bool(v==Decimal(h[0][k])) for k,v in agg.items()}
    return out
try:
    print(json.dumps(calc(),indent=2))
except Exception as e:
    print(json.dumps(dict(error=type(e).__name__,http=getattr(e,'code',None))))
