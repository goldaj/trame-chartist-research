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
    lo=utc(day+'T00:00:00Z');hi=lo+timedelta(minutes=10)
    c=Counter();seen=set()
    for line in data.splitlines():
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
    return dict(c,covered_minutes=len(seen))
def fetch(day):
    req=Request(BASE+'?'+urlencode(dict(**{'from':day},offset=0,sliceSize=10,
        filters=json.dumps([{'channel':'quote','symbols':['XBTUSD']}],separators=(',',':')))),headers={'Accept-Encoding':'gzip'})
    try:
        with urlopen(req,timeout=10) as r:
            raw=r.read(262145);encoding=r.headers.get('Content-Encoding')
    except HTTPError as e:return {'state':f'HTTP {e.code}'}
    except (TimeoutError,URLError) as e:return {'state':type(e).__name__}
    if len(raw)>262144:return {'state':'compressed_limit'}
    if encoding=='gzip' or raw[:2]==b'\x1f\x8b':
        with gzip.GzipFile(fileobj=io.BytesIO(raw)) as z:d=z.read(2097153)
    elif encoding in (None,'identity'):d=raw
    else:return {'state':'unsupported_encoding'}
    if len(d)>2097152:return {'state':'inflate_limit'}
    agg=decode(d,day)
    return dict(state='ok' if agg.get('quotes',0)>0 else 'no_quote_records',sha256=sha256(d).hexdigest(),counts=agg)
if __name__=='__main__':
    toy=b'2021-06-01T00:00:05Z {"table":"quote","data":[{"symbol":"XBTUSD","bidSize":100,"askSize":101,"timestamp":"2021-06-01T00:00:06Z"}]}\n'
    c=decode(toy,'2021-06-01')
    assert c['negative_delay']==1 and c['lots100_bid']==1 and c['lots100_ask']==0
    a=fetch('2021-06-01')
    b={'state':'not requested after access refusal'} if a['state'] in ('HTTP 401','HTTP 403','HTTP 429') else fetch('2021-07-01')
    print(json.dumps(dict(pre=a,post=b),sort_keys=True))
