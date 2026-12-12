import json
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
from urllib.request import urlopen
from urllib.parse import urlencode
url="https://query1.finance.yahoo.com/v8/finance/chart/GLD?"+urlencode(dict(period1=1601510400,period2=1640995200,interval='1d',events='history',includeAdjustedClose='false'))
def run():
    path=Path('tmp-world-gld-market/market.json')
    if not path.exists():
        with urlopen(url,timeout=12) as res: raw=res.read(100001)
        assert len(raw)<=100000
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(raw)
    raw=path.read_bytes()
    result=json.loads(raw)['chart']
    assert result['error'] is None and len(result['result'])==1
    r=result['result'][0];m=r['meta']
    assert m['symbol']=='GLD' and m['currency']=='USD' and m['exchangeTimezoneName']=='America/New_York'
    assert m['exchangeName']=='PCX'
    t=r['timestamp'];q=r['indicators']['quote'][0]
    assert all(1601510400<=u<1640995200 for u in t) and len(set(t))==len(t)
    count=sum(all(q[k][i] is not None for k in ('open','close','high','low','volume')) and q['volume'][i]>0 for i in range(len(t)))
    print('sha',sha256(raw).hexdigest(),'sessions',len(t),'qualified',count)
if __name__=='__main__':run()
