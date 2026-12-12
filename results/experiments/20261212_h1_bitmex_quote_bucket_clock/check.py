from datetime import datetime, timedelta, timezone
from hashlib import sha256
import json
from statistics import mean
from urllib.parse import urlencode
from urllib.request import urlopen
from urllib.error import HTTPError, URLError

URL='https://www.bitmex.com/api/v1/quote/bucketed'
end=datetime(2021,1,4,1,tzinfo=timezone.utc)

def acquire(bin_, n):
    def utc(t):return t.isoformat().replace('+00:00','Z')
    step=timedelta(minutes=1 if bin_=='1m' else 60)
    start=end-step*(n-1)
    args=urlencode(dict(binSize=bin_,symbol='XBTUSD',count=n,partial='false',reverse='false',startTime=utc(start),endTime=utc(end)))
    try:
        with urlopen(URL+'?'+args,timeout=8) as r: body=r.read(102401)
    except HTTPError as e:return {'state':f'HTTP {e.code}'},None
    except (TimeoutError, URLError) as e:return {'state':type(e).__name__},None
    if len(body)>102400:return {'state':'size_limit'},None
    res={'state':'received','sha256':sha256(body).hexdigest(),'bytes':len(body)}
    rows=json.loads(body)
    assert isinstance(rows,list)
    res['rows']=len(rows)
    expected={start+i*step for i in range(n)}
    out={}
    invalid=0
    for r in rows:
        t=datetime.fromisoformat(r['timestamp'].replace('Z','+00:00'))
        a,b=r.get('askSize'),r.get('bidSize')
        if (t not in expected or t in out or r.get('symbol')!='XBTUSD'
            or not all(isinstance(s,int) and s>=0 for s in (a,b)) or a+b==0
            or not 0<r['bidPrice']<=r['askPrice']):
            invalid+=1
            continue
        out[t]=(b-a)/(a+b)
    res.update(valid=len(out),invalid=invalid,zero_sign_count=sum(v==0 for v in out.values()))
    return res,out if invalid==0 and set(out)==expected else None

def sign(x):return (x>0)-(x<0)
if __name__=='__main__':
    a,x=acquire('1m',60)
    if a['state'] in ('HTTP 403','HTTP 429'): b,y={'state':'not requested after access refusal'},None
    else:b,y=acquire('1h',1)
    comp=None if x is None or y is None else dict(
        hourly_same_sign_as_last_minute=sign(y[end])==sign(x[end]),
        hourly_same_sign_as_mean=sign(y[end])==sign(mean(x.values())),
        endpoint_same_sign_as_mean=sign(x[end])==sign(mean(x.values())))
    print(json.dumps({'minute':a,'hour':b,'comparison':comp},sort_keys=True))
