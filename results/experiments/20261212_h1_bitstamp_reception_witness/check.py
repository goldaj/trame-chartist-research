from urllib.request import urlopen,Request
from urllib.parse import urlparse
from hashlib import sha256
from io import BytesIO
from gzip import GzipFile
import csv
import numpy as np
URL='https://datasets.tardis.dev/v1/bitstamp/quotes/2019/07/01/BTCUSD.csv.gz'
COMP=24*1024**2
DECOMP=64*1024**2
def run():
    with urlopen(Request(URL,headers={'Accept-Encoding':'identity'}),timeout=10) as r:
        assert r.status==200 and urlparse(r.geturl()).hostname=='datasets.tardis.dev'
        size=r.headers.get('Content-Length')
        if size and int(size)>COMP:raise ValueError('beyond compressed budget')
        raw=r.read(COMP+1);assert len(raw)<=COMP
    print('compressed bytes/hash',len(raw),sha256(raw).hexdigest())
    bytes_read=0
    def lines(f):
        nonlocal bytes_read
        for line in f:
            bytes_read+=len(line);assert bytes_read<=DECOMP
            yield line.decode('ascii')
    start=np.datetime64('2019-07-01','s').astype(int)*10**6
    end=start+86400*10**6
    delay=[];a=[];b=[];errors=0
    n=0
    with GzipFile(fileobj=BytesIO(raw)) as z:
        reader=csv.DictReader(lines(z))
        need={'exchange','symbol','timestamp','local_timestamp','ask_price','bid_price'}
        assert need.issubset(reader.fieldnames)
        for row in reader:
            n+=1
            assert row['symbol']=='BTCUSD' and row['exchange']=='bitstamp'
            rec=int(row['local_timestamp']);tx=int(row['timestamp'])
            assert start<=rec<end and abs(rec-tx)<86400*10**6
            delay.append(rec-tx)
            try:
                bid,ask=float(row['bid_price']),float(row['ask_price'])
                valid=np.isfinite([bid,ask]).all() and 0<bid<=ask
            except ValueError:valid=False
            a.append(rec);b.append(valid);errors+=not valid
    t=np.asarray(a);valid=np.asarray(b);x=np.asarray(delay)
    diff=np.diff(t);print('rows',n,'decompressed bytes',bytes_read,'invalid quote',errors,'backward receives',int((diff<0).sum()),'tied receives',int(sum(diff==0)))
    print('delay negative',int(sum(x<0)),'equal',int(sum(x==0)),'delay ms quantiles',np.quantile(x/1000,[.01,.5,.95,.99]))
    key=np.argsort(t,kind='stable')
    tt=t[key];ok=valid[key]
    check=np.arange(start+60*10**6,end+1,60*10**6)
    idx=np.searchsorted(tt,check,side='left')-1
    fresh=(idx>=0)&ok[np.maximum(0,idx)]&(check-tt[np.maximum(0,idx)]<=180*10**6)
    print('strict checkpoints available',int(fresh.sum()),'of',len(check),'unique minutes with any receipt',len(np.unique(t//(60*10**6))))
if __name__=='__main__':run()
