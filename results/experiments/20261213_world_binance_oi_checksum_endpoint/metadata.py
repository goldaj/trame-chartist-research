from urllib.request import urlopen
from urllib.error import URLError, HTTPError
from concurrent.futures import ThreadPoolExecutor
import json,re

def parse(b,n):
    m=re.fullmatch(r'([A-Fa-f0-9]{64})\s+\*?([^\r\n]+)\s*',b.decode('ascii'))
    return m.group(1).lower() if m and m.group(2).strip()==n else None
assert parse(b'a'*64+b'  TEST.zip\n','TEST.zip')=='a'*64
assert parse(b'a'*64+b'  TEST.zip\n','OTHER.zip') is None
def check(d):
    assert d<'2022-01-01'
    name='BTCUSDT-metrics-'+d+'.zip'
    u='https://s3-ap-northeast-1.amazonaws.com/data.binance.vision/data/futures/um/daily/metrics/BTCUSDT/'+name+'.CHECKSUM'
    try:
        with urlopen(u,timeout=7) as f:
            if f.geturl()!=u:return d,dict(error='redirect')
            b=f.read(513)
        assert len(b)<=512
        return d,dict(sha256=parse(b,name),format_ok=parse(b,name) is not None,bytes=len(b))
    except (HTTPError,URLError,TimeoutError) as e:
        return d,dict(error=type(e).__name__,http=getattr(e,'code',None),timeout=isinstance(getattr(e,'reason',e),TimeoutError))
with ThreadPoolExecutor(max_workers=2) as ex: out=dict(ex.map(check,('2021-10-15','2021-12-15')))
print(json.dumps(out,indent=2))
