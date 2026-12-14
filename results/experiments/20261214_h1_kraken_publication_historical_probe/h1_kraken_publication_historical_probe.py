from datetime import datetime,timezone
from urllib.parse import urlencode
from urllib.request import urlopen,Request
from urllib.error import HTTPError,URLError
from statistics import median
import json
def run():
    out={}
    for d in ('2016-12-01','2021-11-01'):
        a=d+'T12:00:00Z';b=d+'T12:01:00Z'
        url='https://api.kraken.com/0/public/PostTrade?'+urlencode(dict(symbol='BTC/USD',from_ts=a,to_ts=b,count=1000))
        c=out[d]={}
        try:
            with urlopen(Request(url,headers={'Accept':'application/json'}),timeout=8) as r:
                body=r.read(1024*1024+1);c['http']=r.status;c['bytes']=len(body)
        except (HTTPError,URLError,TimeoutError) as e:
            c['http']=getattr(e,'code',None);c['error']=type(e).__name__
            if c['http'] in (403,429):break
            continue
        if len(body)>1024*1024:c['error']='size_limit';continue
        try:
            z=json.loads(body);w=z.get('result',{}).get('trades',[])
        except (ValueError,TypeError):
            c['error']='non_json';continue
        c['api_error']=z.get('error',[]);c['rows']=len(w)
        dt=lambda x:datetime.fromisoformat(x.replace('Z','+00:00'))
        pick=[x for x in w if 'trade_ts' in x and a[:16]<=x['trade_ts'][:16]<=b[:16] and dt(a)<dt(x['trade_ts'])<=dt(b)]
        c['in_window']=len(pick)
        c['unique_trade_ids']=len({x.get('trade_id') for x in pick})
        c['trade_and_publication_clock']=sum('publication_ts' in x for x in pick)
        p=[(dt(x['publication_ts'])-dt(x['trade_ts'])).total_seconds() for x in pick if x.get('publication_ts') and x['publication_ts'][:4] in ('2016','2021')]
        c['publication_times_in_scope']=len(p);c['pub_minus_match_median_s']=median(p) if p else None
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
