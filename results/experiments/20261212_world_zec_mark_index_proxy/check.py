import csv, hashlib, io, json, statistics, zipfile
from urllib.request import urlopen
from urllib.error import URLError

FIRST=1638316800000
END=1640995200000
HOUR=3600000
def get(u):
    with urlopen(u,timeout=5) as r:
        return r.read(1000000)
def load(k):
    family=k+'PriceKlines'
    name='ZECUSDT-1h-2021-12.zip'
    url=f'https://data.binance.vision/data/futures/um/monthly/{family}/ZECUSDT/1h/{name}'
    try:
        raw=get(url)
        pin=get(url+'.CHECKSUM').decode().split()[0].lower()
    except (URLError,TimeoutError) as e:
        return {},dict(error=getattr(e,'code',type(e).__name__))
    assert hashlib.sha256(raw).hexdigest()==pin
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        assert len(z.namelist())==1
        rows=list(csv.reader(io.StringIO(z.read(z.namelist()[0]).decode())))
    d={}
    seen=set()
    bad=dups=0
    for row in rows:
        if row[0].lower() in ('open_time','opentime'): continue
        t,c=int(row[0]),int(row[6])
        if c+1>=END: continue
        x=float(row[4])
        if t in seen:
            d.pop(t,None)
            dups+=1
        elif not (FIRST<=t<END and t%HOUR==0 and c==t+HOUR-1 and 0<x<float('inf')):
            bad+=1
        else:
            d[t]=x
        seen.add(t)
    return d,dict(valid=len(d),invalid=bad,duplicate=dups,sha256=pin)

def band(x): return 1 if x>5 else -1 if x<-5 else 0
if __name__=='__main__':
    assert (band(-6),band(-5),band(5),band(6))==(-1,0,0,1)
    m,ms=load('mark')
    i,ins=load('index')
    p={t:10000*(m[t]/i[t]-1) for t in m.keys()&i.keys()}
    paired=[t for t in p if t-HOUR in p]
    print(json.dumps(dict(mark=ms,index=ins,matched=len(p),paired=len(paired),
       band_switched=sum(band(p[t])!=band(p[t-HOUR]) for t in paired),
       median=statistics.median(p.values()) if p else None,
       quartiles=statistics.quantiles(p.values(),n=4,method='inclusive') if len(p)>1 else None)))
