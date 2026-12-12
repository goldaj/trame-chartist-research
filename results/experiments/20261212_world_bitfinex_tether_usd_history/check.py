import json
from hashlib import sha256
from pathlib import Path
from decimal import Decimal as D
from datetime import datetime,timezone
from urllib.request import urlopen
from urllib.parse import urlencode
def utc(s):return int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
a,b=utc("2020-10-01"),utc("2022-01-01")
day=86400
def main():
    p=Path("tmp-world-bitfinex-ust/daily.json")
    args=urlencode(dict(start=a*1000,end=b*1000-1,sort=1,limit=(b-a)//day))
    u="https://api-pub.bitfinex.com/v2/candles/trade:1D:tUSTUSD/hist?"+args
    if not p.exists():
        with urlopen(u,timeout=12) as r:raw=r.read(100001)
        assert len(raw)<=100000
        p.parent.mkdir(exist_ok=True)
        p.write_bytes(raw)
    raw=p.read_bytes()
    rows=json.loads(raw,parse_float=D)
    candles={}
    assert isinstance(rows,list)
    for row in rows:
        t,O,C,H,L,V=row
        assert t%(day*1000)==0 and a*1000<=t<b*1000 and t//1000 not in candles
        assert 0<L<=min(O,C)<=max(O,C)<=H and V>=0
        candles[t//1000]=V>0
    print('sha',sha256(raw).hexdigest())
    for lo,hi in [(a,utc('2021-01-01')),(utc('2021-01-01'),b),(a,utc('2020-12-11'))]:
        print((hi-lo)//day,sum(lo<=t<hi for t in candles),sum(v and lo<=t<hi for t,v in candles.items()))
    old=Path("tmp-world-usdt-daily/source.json").read_bytes()
    assert sha256(old).hexdigest()=='939e1a110c46cbf0544e28e6db392ab69eb1e2fe65fcc2a66abe37b631043425'
    old_positive={int(k['timestamp']) for k in json.loads(old)['data']['ohlc'] if D(k['volume'])>0}
    print('shared positive',len(old_positive&{t for t,v in candles.items() if v}))
if __name__=='__main__':main()
