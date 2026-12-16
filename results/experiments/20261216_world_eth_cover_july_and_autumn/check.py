from concurrent.futures import ThreadPoolExecutor
from urllib.request import urlopen
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
from datetime import datetime,timezone
import calendar,csv,json
MONTHS=['2019-10','2019-11']
PAIRS=('ETHUSDT','ETHBTC')
P=Path('world_0416_eth_archive')
P.mkdir(exist_ok=True)
def get(url,n):
    with urlopen(url,timeout=6) as f:
        assert f.status==200
        a=f.read(n+1); assert len(a)<=n
        return a
def read(task):
    p,mo=task; md=f'{p}-1h-{mo}.zip'
    base=f'https://data.binance.vision/data/spot/monthly/klines/{p}/1h/{md}'
    try:
        tag=get(base+'.CHECKSUM',160)
        sig,name=tag.decode('ascii').split()
        raw=get(base,75000)
        assert sha256(raw).hexdigest()==sig and name.lstrip('*')==md
        with ZipFile(BytesIO(raw)) as z:
            fn=md.replace('.zip','.csv')
            assert z.namelist()==[fn] and z.getinfo(fn).file_size<1000000
            rows=list(csv.reader(z.read(fn).decode().splitlines()))
        times=[]; incomplete=0; trade_times=[]
        for r in rows:
            assert len(r)==12
            a,b=int(r[0]),int(r[6]); assert a%3600000==0 and a<=b<=a+3599999
            if b!=a+3599999:
                incomplete+=1
                continue
            if int(r[8])>0:trade_times.append(a//1000)
            assert datetime.fromtimestamp(a/1000,timezone.utc).strftime('%Y-%m')==mo
            times.append(a//1000)
        assert all(b>a for a,b in zip(times,times[1:]))
        (P/md).write_bytes(raw);(P/(md+'.CHECKSUM')).write_bytes(tag)
        Y,M=map(int,mo.split('-')); count=calendar.monthrange(Y,M)[1]*24
        return dict(pair=p,month=mo,n=len(times),month_hours=count,first=datetime.fromtimestamp(times[0],timezone.utc).isoformat(),last=datetime.fromtimestamp(times[-1],timezone.utc).isoformat(),incomplete=incomplete,traded=len(trade_times),first_traded=datetime.fromtimestamp(trade_times[0],timezone.utc).isoformat() if trade_times else None,gap_hours=sum((b-a)//3600-1 for a,b in zip(times,times[1:])),sha=sig)
    except Exception as e:
        return dict(pair=p,month=mo,error=type(e).__name__,status=getattr(e,'code',None))
if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=2) as pool:
        out=list(pool.map(read,[('ETHUSDT','2021-07')]+[(a,b) for b in MONTHS for a in PAIRS]))
    print(json.dumps(out,indent=2))
