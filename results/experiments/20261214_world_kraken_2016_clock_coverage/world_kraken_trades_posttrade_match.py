from datetime import datetime
from urllib.parse import urlencode
from urllib.request import urlopen,Request
from urllib.error import HTTPError,URLError
from statistics import median
from decimal import Decimal as D, ROUND_HALF_UP
from collections import Counter
import json
def get(path,params):
    try:
        with urlopen(Request('https://api.kraken.com/0/public/'+path+'?'+urlencode(params),headers={'Accept':'application/json'}),timeout=7) as h:
            b=h.read(1000001);s=h.status
        return s,json.loads(b,parse_float=D) if len(b)<=1000000 else {}
    except (HTTPError,URLError,TimeoutError,ValueError) as e:
        return getattr(e,'code',0) or 0,{}
def dt(x):return datetime.fromisoformat(x.replace('Z','+00:00'))
def us(t):return int((D(str(t))*1000000).to_integral_value(rounding=ROUND_HALF_UP))
def run():
    output={};recent={}
    for d in ('2016-12-01','2021-11-01'):
        a=d+'T12:00:00Z';b=d+'T12:01:00Z';start=int(dt(a).timestamp());stop=int(dt(b).timestamp())
        s,z=get('Trades',dict(pair='XXBTZUSD',since=(start-1)*1000000000+999999999,count=500))
        c=output[d]={'trades_http':s,'error':z.get('error',[])}
        if s in (403,429):return output
        raw=z.get('result',{}).get('XXBTZUSD',[])
        W=[r for r in raw if start<r[2]<=stop]
        c.update(trades_n=len(W),side_valid=sum(r[3] in ('b','s') for r in W),page_past_end=any(r[2]>stop for r in raw))
        if d[:4]=='2021':recent={d:(a,b,W)}
    for d,(a,b,W) in recent.items():
        s,z=get('PostTrade',dict(symbol='BTC/USD',from_ts=a,to_ts=b,count=1000))
        c=output[d];c['posttrade_http']=s;c['posttrade_error']=z.get('error',[])
        if s in (403,429):return output
        P=[x for x in z.get('result',{}).get('trades',[]) if dt(a)<dt(x['trade_ts'])<=dt(b)]
        if not P:continue
        X=Counter((us(r[2]),D(r[0]),D(r[1])) for r in W)
        Y=Counter((us(dt(r['trade_ts']).timestamp()),D(r['price']),D(r['quantity'])) for r in P)
        keys=X&Y
        ds=[(dt(r['publication_ts'])-dt(r['trade_ts'])).total_seconds() for r in P if r['publication_ts'][:4]=='2021']
        c.update(posttrade_n=len(P),match=sum(keys.values()),match_unique=sum(X[k]==Y[k]==1 for k in keys),scope_delay_rows=len(ds),
                 delays_s=dict(min=min(ds),median=median(ds),max=max(ds),zero=ds.count(0.)) if ds else None)
    return output
if __name__=='__main__':print(json.dumps(run(),indent=2))
