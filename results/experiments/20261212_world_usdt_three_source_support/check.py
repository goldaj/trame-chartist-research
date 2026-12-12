import json, math
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from statistics import median
from itertools import combinations
DAY=86400
END=1640995200

def read(path,pin):
    raw=Path(path).read_bytes()
    assert sha256(raw).hexdigest()==pin
    return json.loads(raw)

def sign(x):
    return int(x>0)-int(x<0)

if __name__=='__main__':
    b=read('tmp-world-usdt-daily/source.json','939e1a110c46cbf0544e28e6db392ab69eb1e2fe65fcc2a66abe37b631043425')['data']
    assert b['pair'].lower().replace('/','')=='usdtusd'
    B={int(x['timestamp'])+DAY:float(x['close']) for x in b['ohlc'] if float(x['volume'])>0 and int(x['timestamp'])+DAY<END}
    r=read('tmp-world-usdt-reference/data_strict.json','fe326bc1c6cd912f428646f46768f815b270211b5bd11cc0de88bc3824fcaa4c')['data']
    F={int(datetime.fromisoformat(x['time'].replace('Z','+00:00')).timestamp())+DAY:float(x['PriceUSD']) for x in r}
    q=read('tmp-world-coinbase-usdt/direct.json','8d1822c711104587ecbb41c4e6041940e68e5a40df60a030473d434966e8ae05')
    C={t+DAY:c for t,l,h,o,c,v in q if t<1640822400 and 0<l<=min(o,c)<=max(o,c)<=h and v>0}
    assert [len(x) for x in (B,C,F)]==[200,240,456]
    all_=B.keys()&C.keys()&F.keys()
    assert max(all_)<END
    ds=sorted(all_); adj=[t for t in ds if t-DAY in all_]
    print('levels,adjacent',len(ds),len(adj))
    for (n,x),(m,z) in combinations([('Bitstamp',B),('Coinbase',C),('fixing',F)],2):
        print(n,m, 'median pb',median(abs(math.log(x[t]/z[t]))*1e4 for t in ds),
            'sign agree',sum(sign(x[t]-x[t-DAY])==sign(z[t]-z[t-DAY]) for t in adj))
    for h in (5,10,50):
        flags=lambda q,t: sign(q[t]-1) if abs(math.log(q[t]))*1e4>=h else 0
        bs=[(flags(B,t),flags(C,t),flags(F,t)) for t in ds]
        runs=[]
        last=None; last_sign=0
        for t,(x,z,_) in zip(ds,bs):
            if x!=z or x==0:
                last=None
                continue
            if last is None or t-last!=DAY or x!=last_sign:
                runs.append(0)
            runs[-1]+=1;last=t;last_sign=x
        print(h,'flags',*[sum(bool(x[j]) for x in bs) for j in range(3)],
            'shared,local,opposite',sum(x==z and x!=0 for x,z,_ in bs),sum(bool(x)!=bool(z) for x,z,_ in bs),
            sum(x*z<0 for x,z,_ in bs),'runs',runs)
