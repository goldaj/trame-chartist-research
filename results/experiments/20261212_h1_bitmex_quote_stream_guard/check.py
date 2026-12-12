from collections import Counter
from datetime import datetime,timedelta
from hashlib import sha256
import gzip,io,json
from urllib.request import urlopen,Request
from urllib.parse import urlencode
from urllib.error import HTTPError,URLError

BASE="https://api.tardis.dev/v1/data-feeds/bitmex"
def utc(x):return datetime.fromisoformat(x.replace('Z','+00:00'))
def decode(data,day):
    lo=utc(day+'T12:00:00Z');hi=lo+timedelta(minutes=10)
    c=Counter();seen=set()
    h=sha256();bytes=0;good=set()
    for line in data:
        h.update(line);bytes+=len(line)
        if bytes>16*1024*1024:raise OverflowError('inflate')
        if not line.strip():c['blank_markers']+=1;continue
        prefix,row=line.split(b' ',1)
        v=json.loads(row)
        if v.get('table')!='quote':continue
        arr=utc(prefix.decode())
        for q in v.get('data',[]):
            if q.get('symbol')!='XBTUSD':continue
            if not lo<=arr<hi:
                c['out_of_window']+=1
                continue
            c['quotes']+=1
            seen.add(arr.minute)
            bid,ask=(q.get(k) for k in ('bidPrice','askPrice'))
            if bid is not None and ask is not None and 0<bid<=ask:
                c['valid_price']+=1
                if all(isinstance(q.get(k),int) and q[k]>0 for k in ('bidSize','askSize')):
                    c['valid_price_and_size']+=1
                    good.add(arr.minute)
            ab=[q.get(k) for k in ('bidSize','askSize')]
            for j,label in enumerate(('bid','ask')):
                c['valid_'+label]+=isinstance(ab[j],int) and ab[j]>0
                c['lots100_'+label]+=isinstance(ab[j],int) and ab[j]>0 and ab[j]%100==0
            src=q.get('timestamp')
            if src:
                age=(arr-utc(src)).total_seconds()
                c['with_exchange_timestamp']+=1
                c['negative_delay']+=age<0
                c['over5sec']+=age>5
    return dict(c,covered_minutes=len(seen),qualified_minutes=len(good),bytes=bytes,sha256=h.hexdigest())
def fetch(day):
    req=Request(BASE+'?'+urlencode(dict(**{'from':day},offset=720,sliceSize=10,
        filters=json.dumps([{'channel':'quote','symbols':['XBTUSD']}],separators=(',',':')))),headers={'Accept-Encoding':'gzip'})
    try:
        with urlopen(req,timeout=10) as r:
            raw=r.read(262145);encoding=r.headers.get('Content-Encoding')
    except HTTPError as e:return {'state':f'HTTP {e.code}'}
    except (TimeoutError,URLError) as e:return {'state':type(e).__name__}
    if len(raw)>262144:return {'state':'compressed_limit'}
    if encoding=='gzip' or raw[:2]==b'\x1f\x8b':reader=gzip.GzipFile(fileobj=io.BytesIO(raw))
    elif encoding in (None,'identity'):reader=io.BytesIO(raw)
    else:return {'state':'unsupported_encoding'}
    try:
        with reader:agg=decode(reader,day)
    except OverflowError:return {'state':'inflate_limit'}
    except (ValueError,TypeError) as e:return {'state':type(e).__name__}
    return dict(state='ok' if agg.get('qualified_minutes')==10 else 'incomplete',counts=agg)
if __name__=='__main__':
    toy=b'2021-07-01T12:00:05Z {"table":"quote","data":[{"symbol":"XBTUSD","bidPrice":1,"askPrice":2,"bidSize":100,"askSize":101,"timestamp":"2021-07-01T12:00:06Z"}]}\n'
    c=decode(io.BytesIO(toy),'2021-07-01')
    assert c['negative_delay']==1 and c['lots100_bid']==1 and c['lots100_ask']==0 and c['qualified_minutes']==1
    print(json.dumps(fetch('2021-07-01'),sort_keys=True))
