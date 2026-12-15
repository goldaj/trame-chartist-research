from pathlib import Path
from urllib.request import urlopen,Request
from urllib.parse import urlencode
from urllib.error import URLError,HTTPError
from concurrent.futures import ThreadPoolExecutor
import sys
valid=Path(sys.argv[5]).read_text()
assert '\nmt={}' in valid
exec(compile(valid.split('\nmt={}',1)[0],sys.argv[5],'exec'))
bins=rr(b,s,t);bs=rr(a,s,t)
def basis(mode,step):
    lo=s-2*H; hi=t+H
    assert 1577836800<=lo<hi<END
    params=urlencode(dict(start=lo*1000,end=hi*1000-1,sort=1,limit=300))
    ep=f'https://api-pub.bitfinex.com/v2/candles/trade:{mode}:tUSTUSD/hist?'+params
    f=out/f'{mode}.json'
    if not f.exists():
        try:
            with urlopen(Request(ep,headers={'User-Agent':'TRAME-historical-audit/1'}),timeout=10) as r:
                bb=r.read(80001)
        except (URLError,TimeoutError) as e:
            return dict(http=e.code) if isinstance(e,HTTPError) else dict(error=type(getattr(e,'reason',e)).__name__)
        assert len(bb)<=80000
        f.write_bytes(bb)
    bb=f.read_bytes();sha=hashlib.sha256(bb).hexdigest()
    rows=json.loads(bb)
    V={}
    if not isinstance(rows,list):return dict(error='not_a_candle_array',sha256=sha)
    for row in rows:
        k,op,cl,h,l,v=row
        assert lo*1000<=k<hi*1000 and k%(step*1000)==0 and k//1000+step not in V
        assert 0<l<=min(op,cl)<=max(op,cl)<=h and v>=0
        if v>0:V[k//1000+step]=cl
    if not (s in V and t in V):
        return dict(n_positive_volume=len(V),available_anchors=int(s in V)+int(t in V),sha256=sha)
    q=np.log(V[t]/V[s])
    adj=bins+q
    return dict(n_positive_volume=len(V),available_anchors=2,sha256=sha,stable_bridge_log_bps=round(q*1e4,2),
         adjusted_btc_log_bps=round(adj*1e4,2),residual_bps=round((adj-bs)*1e4,2),sign=int(adj>0)-int(adj<0))
with ThreadPoolExecutor(max_workers=2) as ex:
    v=list(ex.map(lambda z:basis(*z),(('1m',60),('1h',H))))
print(json.dumps(dict(btc_bitstamp_log_bps=round(bs*1e4,2),btc_binance_log_bps=round(bins*1e4,2),
     raw_diff_bps=round((bins-bs)*1e4,2),minute=v[0],hour=v[1]),indent=2))
