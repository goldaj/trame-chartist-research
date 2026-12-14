from urllib.request import urlopen,Request
from urllib.error import HTTPError,URLError
from urllib.parse import urlparse
from pathlib import Path
from datetime import datetime
from decimal import Decimal
import gzip,io,csv,hashlib,sys,json
URL='https://public.bybit.com/trading/BTCUSD/BTCUSD2019-10-01.csv.gz'
def run(output):
    try:
        with urlopen(Request(URL,headers={'Accept':'application/gzip'}),timeout=12) as h:
            s=h.status
            assert urlparse(h.geturl()).hostname=='public.bybit.com'
            z=h.read(8_000_001)
    except (HTTPError,URLError,TimeoutError) as e:
        return dict(http=getattr(e,'code',0) or 0,network_success=False)
    if len(z)>8_000_000:return dict(http=s,capped_compressed=True)
    with gzip.GzipFile(fileobj=io.BytesIO(z)) as f: b=f.read(80_000_001)
    if len(b)>80_000_000:return dict(http=s,capped_decompressed=True,bytes=len(z))
    t0=int(datetime.fromisoformat('2019-10-01T00:00:00+00:00').timestamp())
    count=bad=side=back=ties=wrong_pair=0;ids=set();id_n=0;prev=None
    readers=csv.DictReader(io.StringIO(b.decode('utf-8-sig')))
    for r in readers:
        t=Decimal(r['timestamp']);count+=1
        if not t0<=t<t0+86400:
            bad+=1;continue
        side+=r.get('side','').lower() in ('buy','sell')
        wrong_pair+=r.get('symbol')!='BTCUSD'
        if prev is not None:back+=t<prev;ties+=t==prev
        prev=t
        k=r.get('trdMatchID')
        if k:id_n+=1;ids.add(k)
    sha=hashlib.sha256(z).hexdigest()
    if not bad and not wrong_pair and count:output.write_bytes(z)
    return dict(http=s,sha256=sha,compressed_bytes=len(z),raw_bytes=len(b),columns=readers.fieldnames,
                n=count,invalid_day=bad,wrong_pair=wrong_pair,valid_side=side,
                backwards_adjacent=back,tied_adjacent=ties,nonempty_id=id_n,distinct_id=len(ids))
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1])),indent=2))
