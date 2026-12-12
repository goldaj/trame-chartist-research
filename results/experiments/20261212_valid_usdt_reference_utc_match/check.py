from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
from decimal import Decimal as D
import json
DAY=24*3600
END=int(datetime(2022,1,1,tzinfo=timezone.utc).timestamp())
def s(x):return int(x>0)-int(x<0)
def med(a):
    z=sorted(a);return (z[len(z)//2]+z[(len(z)-1)//2])/2
def run():
    b=Path('tmp-world-usdt-daily/source.json').read_bytes()
    assert sha256(b).hexdigest()=='939e1a110c46cbf0544e28e6db392ab69eb1e2fe65fcc2a66abe37b631043425'
    b=json.loads(b)['data']; assert b['pair'].lower().replace('/','')=='usdtusd'
    market={int(x['timestamp'])+DAY:D(x['close']) for x in b['ohlc'] if D(x['volume'])>0 and int(x['timestamp'])+DAY<END}
    r=Path('tmp-world-usdt-reference/data_strict.json').read_bytes()
    assert sha256(r).hexdigest()=='fe326bc1c6cd912f428646f46768f815b270211b5bd11cc0de88bc3824fcaa4c'
    fix={int(datetime.fromisoformat(x['time'].replace('Z','+00:00')).timestamp())+DAY:D(x['PriceUSD'])
         for x in json.loads(r)['data']}
    assert len(fix)==456 and max(fix)<END
    ds=sorted(t for t in market if all(t+x*DAY in fix for x in (-1,0,1)))
    prior=set(ds)
    pairs=[t for t in ds if t-DAY in prior]
    print('matched',len(ds),'pairs',len(pairs))
    for label,step in [('fixing',0),('label as fixing',1),('delayed',-1)]:
        shift=step*DAY
        print(label,'abs median bps',float(med([abs(market[t]-fix[t+shift])/market[t]*10000 for t in ds])),
              'band sign matches',sum(s(market[t]-market[t-DAY])==s(fix[t+shift]-fix[t-DAY+shift]) for t in pairs))
if __name__=='__main__':run()
