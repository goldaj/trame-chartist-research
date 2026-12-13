from urllib.request import urlopen
from urllib.error import URLError, HTTPError
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import csv, io, json, zipfile, hashlib
from decimal import Decimal, InvalidOperation

def read(url,maxbytes):
    with urlopen(url,timeout=7) as f:
        assert f.geturl()==url
        b=f.read(maxbytes+1)
    assert len(b)<=maxbytes
    return b
def numeric(x):
    try:return Decimal(x).is_finite()
    except (InvalidOperation,TypeError):return False
def calc(rows,d):
    assert rows and all(r['symbol']=='BTCUSDT' for r in rows)
    by={}
    dup=bad=0
    for r in rows:
        t=datetime.fromisoformat(r['create_time'])
        assert t.date().isoformat()==d and t.minute%5==t.second==t.microsecond==0
        i=t.hour*12+t.minute//5
        if i in by:
            if by[i]==r: dup+=1
            else: bad+=1
        else: by[i]=r
    fields={k:sum(numeric(r[k]) for r in by.values()) for k in rows[0] if k not in ('create_time','symbol')}
    return dict(records=len(rows),unique=len(by),duplicates=dup,conflicts=bad,first_slot=min(by),last_slot=max(by),
                missing_expected=288-len(by),fields=fields)
def go(d):
    assert d<'2022-01-01'
    u='https://data.binance.vision/data/futures/um/daily/metrics/BTCUSDT/BTCUSDT-metrics-'+d+'.zip'
    stage='zip'
    try:
        raw=read(u,150000)
        sha=hashlib.sha256(raw).hexdigest()
        stage='checksum'
        assert sha==read(u+'.CHECKSUM',512).decode().split()[0]
        stage='parse'
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            assert len(z.infolist())==1 and z.infolist()[0].file_size<=500000
            rows=list(csv.DictReader(io.StringIO(z.read(z.namelist()[0]).decode())))
        return d,dict(sha256=sha,**calc(rows,d))
    except (HTTPError,URLError,TimeoutError) as e:
        return d,dict(stage=stage,error=type(e).__name__,http=getattr(e,'code',None))
fixture=[dict(symbol='BTCUSDT',create_time='2021-10-15 00:00:00',sum_open_interest='1',ratio='nan')]
assert calc(fixture*2,'2021-10-15')['duplicates']==1
assert calc(fixture,'2021-10-15')['fields']=={'sum_open_interest':1,'ratio':0}
with ThreadPoolExecutor(max_workers=2) as ex: out=dict(ex.map(go,('2021-10-15','2021-12-15')))
print(json.dumps(out,indent=2,sort_keys=True))
