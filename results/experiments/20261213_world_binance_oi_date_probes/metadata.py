from urllib.request import urlopen,Request
from urllib.error import URLError,HTTPError
from concurrent.futures import ThreadPoolExecutor
from email.utils import parsedate_to_datetime
from datetime import date
import json

days=('2020-09-15','2020-10-15','2020-12-15','2021-02-15','2021-04-15','2021-07-15','2021-10-15','2021-12-15')
def check(d):
    assert d<'2022-01-01'
    u='https://data.binance.vision/data/futures/um/daily/metrics/BTCUSDT/BTCUSDT-metrics-'+d+'.zip'
    try:
        with urlopen(Request(u,method='HEAD'),timeout=7) as r:
            assert r.geturl()==u
            size=int(r.headers.get('Content-Length') or 0)
            lm=r.headers.get('Last-Modified')
            return d,dict(http=r.status,zip_present=r.status in (200,206) and size>0,
                           bytes=size,mod_age_days=(parsedate_to_datetime(lm).date()-date.fromisoformat(d)).days if lm else None)
    except HTTPError as e:return d,dict(http=e.code,missing=e.code==404)
    except (URLError,TimeoutError) as e:
        return d,dict(network=type(e).__name__,timeout=isinstance(getattr(e,'reason',e),TimeoutError))
with ThreadPoolExecutor(max_workers=2) as ex:out=dict(ex.map(check,days))
print(json.dumps(out,indent=2,sort_keys=True))
