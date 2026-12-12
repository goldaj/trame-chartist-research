import csv, hashlib, io, json, math, zipfile
from datetime import datetime, timedelta
from urllib.request import urlopen
from urllib.error import URLError

DATES=('2021-01-01','2021-05-15','2021-12-15')
COINS=('BTCUSDT','ZECUSDT')
def get(url):
    with urlopen(url,timeout=4) as r:
        return r.read(1000000)
def load(coin,day):
    name=f'{coin}-metrics-{day}.zip'
    url=f'https://data.binance.vision/data/futures/um/daily/metrics/{coin}/{name}'
    try:
        blob=get(url)
        pin=get(url+'.CHECKSUM').decode().split()[0].lower()
    except URLError as e:
        return {},dict(error=getattr(e,'code',type(e).__name__))
    assert hashlib.sha256(blob).hexdigest()==pin
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        assert z.namelist()==[name[:-4]+'.csv']
        rows=list(csv.DictReader(io.StringIO(z.read(z.namelist()[0]).decode())))
    d={}
    dup=bad=0
    start=datetime.fromisoformat(day)
    for row in rows:
        t=datetime.fromisoformat(row['create_time'])
        units=float(row['sum_open_interest'])
        value=float(row['sum_open_interest_value'])
        if t in d:
            dup+=1
            d[t]=None
        elif (not start<=t<start+timedelta(days=1) or t.minute%5 or t.second or t.microsecond
              or row['symbol']!=coin or not all(math.isfinite(x) and x>0 for x in (units,value))):
            bad+=1
        else:
            d[t]=(units,value/units,value)
    return {t:v for t,v in d.items() if v is not None},dict(rows=len(rows),duplicate=dup,bad=bad,sha256=pin)
def direction(a,b):
    return int(a>b)-int(a<b)
if __name__=='__main__':
    assert direction(2,1)==1 and direction(2*3,1*8)==-1
    summary={}
    for day in DATES:
        rows={}
        status={}
        for coin in COINS:
            rows[coin],status[coin]=load(coin,day)
        common=set.intersection(*(set(src) for src in rows.values()))
        hours=sorted(t for t in common if t.minute==0 and t-timedelta(hours=1) in common)
        changes={c:[(direction(rows[c][t][0],rows[c][t-timedelta(hours=1)][0]),direction(rows[c][t][2],rows[c][t-timedelta(hours=1)][2])) for t in hours] for c in COINS}
        summary[day]=dict(status=status,common_5m=len(common),hour_pairs=len(hours),
          units_not_value={c:sum(u!=v for u,v in changes[c]) for c in COINS},
          units_btc_not_zec=sum(a[0]!=b[0] for a,b in zip(*(changes[c] for c in COINS))))
    print(json.dumps(summary,sort_keys=True))
