import json
from hashlib import sha256
from pathlib import Path
from decimal import Decimal
from datetime import datetime
from urllib.request import urlopen
from urllib.parse import urlencode
def main():
    folder=Path("tmp-world-usdt-reference");folder.mkdir(exist_ok=True)
    file=folder/"early.json"
    u="https://community-api.coinmetrics.io/v4/timeseries/asset-metrics?"+urlencode(dict(assets='usdt',metrics='PriceUSD',frequency='1d',start_time='2017-01-01',end_time='2020-09-30',page_size=1500))
    if file.exists(): b=file.read_bytes()
    else:
        with urlopen(u,timeout=12) as r:b=r.read(128001)
        assert len(b)<=128000
        file.write_bytes(b)
    j=json.loads(b);assert not j.get('next_page_url') and 'data' in j
    tokens={}
    for x in j['data']:
        assert x['asset']=='usdt'
        dt=datetime.fromisoformat(x['time'].replace('Z','+00:00'))
        assert dt.utcoffset().total_seconds()==0 and not (dt.hour or dt.minute or dt.second)
        k=dt.date().isoformat()
        assert '2017-01-01'<=k<='2020-09-30' and k not in tokens
        z=Decimal(x['PriceUSD'])
        assert z.is_finite() and z>0
        tokens[k]=z
    from collections import Counter
    last=json.loads((folder/"data_strict.json").read_bytes())['data']
    assert min(x['time'][:10] for x in last)=='2020-10-01' and max(tokens)=='2020-09-30'
    print('sha',sha256(b).hexdigest(),'n',len(tokens),'years',dict(Counter(k[:4] for k in tokens)),
          'months before 2020',len({k[:7] for k in tokens if k<'2020-01-01'}))
if __name__=='__main__':main()
