import json
from hashlib import sha256
from pathlib import Path
from decimal import Decimal
from datetime import datetime
from urllib.request import urlopen
from urllib.parse import urlencode
def main():
    folder=Path("tmp-world-usdt-reference");folder.mkdir(exist_ok=True)
    file=folder/"data_strict.json"
    u="https://community-api.coinmetrics.io/v4/timeseries/asset-metrics?"+urlencode(dict(assets='usdt',metrics='PriceUSD',frequency='1d',start_time='2020-10-01',end_time='2021-12-30',page_size=500))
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
        assert '2020-10-01'<=k<='2021-12-30' and k not in tokens
        z=Decimal(x['PriceUSD'])
        assert z.is_finite() and z>0
        tokens[k]=z
    print('sha',sha256(b).hexdigest(),'n',len(tokens),'2020',sum(k[:4]=='2020' for k in tokens),
          '2021',sum(k[:4]=='2021' for k in tokens),'early',sum(k<'2020-12-11' for k in tokens))
if __name__=='__main__':main()
