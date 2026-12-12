import csv,io,zipfile,json
from urllib.request import urlopen
from urllib.error import URLError,HTTPError
from hashlib import sha256
from datetime import datetime,timezone
DAY='2021-12-24'
BASE='https://data.binance.vision/data/spot/daily/klines'
def audit(sym):
    p=f'{BASE}/{sym}/1h/{sym}-1h-{DAY}.zip'
    def read(q):
        with urlopen(q,timeout=6) as r:
            return r.read(100001)
    data=read(p)
    pin=read(p+'.CHECKSUM').decode().split()[0]
    assert len(data)<=100000 and sha256(data).hexdigest()==pin
    start=int(datetime.fromisoformat(DAY).replace(tzinfo=timezone.utc).timestamp()*1000)
    good=set()
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        assert len(z.namelist())==1
        for row in csv.reader(io.StringIO(z.read(z.namelist()[0]).decode())):
            if row[0].lower() in ('opentime','open_time'):continue
            a,b=int(row[0]),int(row[6])
            assert start<=a<start+86400000 and (a-start)%3600000==0 and b==a+3599999
            assert a not in good
            good.add(a)
    return dict(n=len(good),hour_of_interest_present=(start+4*3600000 in good),sha=pin)
if __name__=="__main__":
    d={}
    for sym in ('ETHUSDT','PAXGUSDT'):
        try:d[sym]=audit(sym)
        except HTTPError as e:d[sym]={'state':f'HTTP {e.code}'}
        except (URLError,TimeoutError) as e:d[sym]={'state':type(e).__name__}
    print(json.dumps(d,sort_keys=True))
