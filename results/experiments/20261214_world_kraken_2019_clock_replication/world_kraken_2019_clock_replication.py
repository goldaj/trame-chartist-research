from collections import defaultdict
from decimal import Decimal as D
from datetime import datetime
import json,re
from statistics import median
from world_kraken_trades_posttrade_match import get

def iso_ns(s):
    m=re.fullmatch(r'(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2})(?:\.(\d{1,9}))?Z',s)
    if not m:raise ValueError('unsupported UTC format')
    return int(datetime.fromisoformat(m[1]+'+00:00').timestamp())*10**9+int((m[2] or '').ljust(9,'0'))

def epoch_ns(t):
    x=D(t)*10**9
    if x!=x.to_integral_value():raise ValueError('subnanosecond')
    return int(x)

def stats(x):
    return dict(n=len(x),median_ns=median(x) if x else None,min_ns=min(x) if x else None,max_ns=max(x) if x else None,
                within_abs_ns={k:sum(abs(z)<=k for z in x) for k in (0,500,1000,1000000)})

def run():
    assert iso_ns('1970-01-01T00:00:00.012345678Z')==12345678
    assert epoch_ns(D('0.012345678'))==12345678
    a,b='2019-01-17T12:00:00Z','2019-01-17T13:00:00Z'
    t,u=iso_ns(a),iso_ns(b)
    s,T=get('Trades',dict(pair='XXBTZUSD',since=t-1,count=500))
    out=dict(trades_status=s,trades_error=T.get('error',[]))
    if s in (403,429):return out
    s,P=get('PostTrade',dict(symbol='BTC/USD',from_ts=a,to_ts=b,count=1000))
    out.update(posttrade_status=s,posttrade_error=P.get('error',[]))
    X=defaultdict(list);Y=defaultdict(list);source=[]
    rows=T.get('result',{}).get('XXBTZUSD',[])
    out.update(trades_page_rows=len(rows), page_past_end=any(epoch_ns(r[2])>u for r in rows))
    for r in rows:
        h=epoch_ns(r[2])
        if t<h<=u:X[D(r[0]),D(r[1])].append(h)
    for r in P.get('result',{}).get('trades',[]):
        h=iso_ns(r['trade_ts'])
        if t<h<=u:
            Y[D(r['price']),D(r['quantity'])].append(h)
            source.append(iso_ns(r['publication_ts'])-h)
    shared=X.keys()&Y.keys()
    unique=[Y[k][0]-X[k][0] for k in shared if len(X[k])==len(Y[k])==1]
    out.update(rows_trades=sum(map(len,X.values())),rows_posttrade=sum(map(len,Y.values())),
               shared_keys=len(shared),ambiguous_keys=len(shared)-len(unique),
               posttrade_minus_trades_ns=stats(unique),publication_minus_transaction_ns=stats(source))
    return out

if __name__=='__main__':print(json.dumps(run(),indent=2))
