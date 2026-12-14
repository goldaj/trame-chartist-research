from collections import Counter
from decimal import Decimal as D
import json
from world_kraken_trades_posttrade_match import get, dt, us

def run():
    a='2016-12-01T12:00:00Z'; b='2016-12-01T13:00:00Z'
    t, u = (int(dt(x).timestamp()) for x in (a,b))
    status,j=get('Trades',dict(pair='XXBTZUSD',since=(t-1)*10**9+999999999,count=500))
    out={'trades_http':status,'trades_error':j.get('error',[])}
    if status in (403,429):return out
    trades=j.get('result',{}).get('XXBTZUSD',[])
    rows=[r for r in trades if t<float(r[2])<=u]
    out.update(page_n=len(trades),trades_n=len(rows),with_side=sum(r[3] in ('b','s') for r in rows),
               page_past_end=any(float(r[2])>u for r in trades))
    status,j=get('PostTrade',dict(symbol='BTC/USD',from_ts=a,to_ts=b,count=1000))
    out.update(posttrade_http=status,posttrade_error=j.get('error',[]))
    P=j.get('result',{}).get('trades',[])
    X=Counter((us(r[2]),D(r[0]),D(r[1])) for r in rows)
    Y=Counter((us(dt(r['trade_ts']).timestamp()),D(r['price']),D(r['quantity'])) for r in P if dt(a)<dt(r['trade_ts'])<=dt(b))
    out.update(posttrade_n=sum(Y.values()),match_unique=sum(X[k]==Y[k]==1 for k in X&Y))
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
