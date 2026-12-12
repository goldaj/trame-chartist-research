from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
from urllib.request import urlopen
from urllib.error import HTTPError,URLError
import csv,io,json,math,sys,zipfile
BASE='https://data.binance.vision/data/spot/monthly/klines/SOLUSDT/1h'
MONTHS=('2020-09','2020-10','2021-09','2021-10')
H=3600000
def read(url,n):
    with urlopen(url,timeout=6) as r:b=r.read(n+1)
    if len(b)>n:raise ValueError('size')
    return b
def inspect(month,b,pin):
    assert sha256(b).hexdigest()==pin
    y,m=map(int,month.split('-'))
    t=int(datetime(y,m,1,tzinfo=timezone.utc).timestamp()*1000)
    u=int(datetime(y,m+1,1,tzinfo=timezone.utc).timestamp()*1000)
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        (member,)=z.infolist()
        assert member.file_size<=512000
        with z.open(member) as f:
            ts=[]
            for row in csv.reader(io.TextIOWrapper(f)):
                if row[0].lower() in ('opentime','open_time'):continue
                assert len(row)==12
                a=int(row[0]);e=int(row[6])
                assert t<=a<u and a%H==0 and e==a+H-1
                px=list(map(float,row[1:5]));volume=float(row[5])
                assert all(math.isfinite(x) and x>0 for x in px) and math.isfinite(volume) and volume>=0
                assert px[2]<=min(px[0],px[3])<=max(px[0],px[3])<=px[1]
                ts.append(a)
    assert ts==sorted(set(ts))
    return dict(rows=len(ts),expected=(u-t)//H,gaps=(u-t)//H-len(ts),sha256=pin)
if __name__=='__main__':
    dst=Path(sys.argv[1]);dst.mkdir(exist_ok=True)
    stats={}
    for month in MONTHS:
        f=f'SOLUSDT-1h-{month}.zip';url=f'{BASE}/{f}'
        try:
            b=read(url,128*1024);c=read(url+'.CHECKSUM',512)
            pin,name=c.decode().split()
            assert name.lstrip('*')==f
            stats[month]=inspect(month,b,pin)
            (dst/f).write_bytes(b);(dst/(f+'.CHECKSUM')).write_bytes(c)
        except HTTPError as e:
            stats[month]={'state':f'HTTP {e.code}'}
            if e.code in (403,429):break
        except (URLError,TimeoutError,ValueError,AssertionError,zipfile.BadZipFile) as e:
            stats[month]={'state':type(e).__name__}
    print(json.dumps(stats,sort_keys=True))
