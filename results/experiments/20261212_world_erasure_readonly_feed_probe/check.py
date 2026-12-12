import json
from hashlib import sha256
from pathlib import Path
from datetime import datetime,timezone
from urllib.parse import urlencode
from urllib.request import urlopen
from urllib.error import URLError
from source_input import assets,vec,read,H

START=int(datetime(2021,12,15,tzinfo=timezone.utc).timestamp())
END=START+6*H
def get(u):
    try:
        with urlopen(u,timeout=6) as r: data=r.read(200000)
    except (URLError,TimeoutError) as e:
        return None,dict(error=getattr(e,'code',type(e).__name__))
    return json.loads(data),dict(response_sha256=sha256(data).hexdigest())
def compare(api,ref):
    a=sorted(api.keys()&ref.keys())
    b=[t for t in a if t-H in api and t-H in ref]
    return dict(matched=len(a),opens_equal=sum(api[t][0]==ref[t][0] for t in a),
        closes_equal=sum(api[t][1]==ref[t][1] for t in a),
        volumes_equal=sum(api[t][2]==ref[t][2] for t in a),
        vector_opportunities=len(b),vectors_equal=sum(vec(api[t],api[t-H])==vec(ref[t],ref[t-H]) for t in b))

def binance(s,folder):
    url='https://data-api.binance.vision/api/v3/klines?'+urlencode(dict(symbol=s,interval='1h',startTime=START*1000,endTime=END*1000-1,limit=6))
    result,status=get(url)
    if result is None:return status
    d={}
    for r in result:
        start,end=int(r[0]),int(r[6])
        assert end==start+H*1000-1 and START*1000<=start<END*1000 and not start%(H*1000)
        t=(end+1)//1000
        assert t not in d
        d[t]=tuple(float(r[i]) for i in [1,4,5])
    ref,_=assets(Path(folder),s)
    # Only use the declared six-hour sample to compare orders.
    ref={t:v for t,v in ref.items() if START<t<=END}
    return status|dict(returned=len(result),inside=len(d))|compare(d,ref)

def bitstamp():
    url='https://www.bitstamp.net/api/v2/ohlc/btcusd/?'+urlencode(dict(step=H,start=START,end=END-1,limit=6,exclude_current_candle='true'))
    result,status=get(url)
    if result is None:return status
    d={}
    arr=result['data']['ohlc']
    for r in arr:
        start=int(r['timestamp'])
        if not START<=start<END:continue
        assert not start%H and start+H not in d
        d[start+H]=tuple(float(r[k]) for k in ('open','close','volume'))
    t,c=read('H1',Path('input'),H)
    ref={int(x):tuple(row[[0,3,4]]) for x,row in zip(t,c) if START<x<=END}
    return status|dict(returned=len(arr),inside=len(d))|compare(d,ref)
if __name__=='__main__':
    assert compare({START+H:(1,2,1)},{START+H:(1,2,2)})['volumes_equal']==0
    print(json.dumps(dict(BTC=bitstamp(),ETH=binance('ETHUSDT','triangle864_sources'),PAXG=binance('PAXGUSDT','gold803/source')),sort_keys=True))
