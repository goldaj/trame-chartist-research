import json
from pathlib import Path
from decimal import Decimal as D
from collections import Counter
import statistics

def observe(rows,a):
    hi,lo=a*D('1.002'),a*D('0.998')
    contact=close=confirmed=None; last=0
    for i,r in enumerate(rows):
        if not r['volume']:
            last=0
            continue
        u,d=r['high']>=hi,r['low']<=lo
        if contact is None and (u or d):
            contact=('double' if u and d else 'up' if u else 'down',i)
        s=1 if r['close']>=hi else -1 if r['close']<=lo else 0
        if s:
            sign='up' if s>0 else 'down'
            if close is None: close=(sign,i)
            if s==last and confirmed is None: confirmed=(sign,i)
        last=s
    return (contact,close,confirmed)

def synth(c,h,l,v=1):return dict(close=D(c),high=D(h),low=D(l),volume=D(v))
case=[synth(100,101,99),synth(101,101,100),synth(100,101,100),synth(101,101,100),synth(101,101,101,0),synth(101,101,101),synth(101,101,101)]
a=D(100)
assert observe(case,a)==(('double',0),('up',1),('up',6))
for i in range(len(case)+1):
    for x,y in zip(observe(case[:i],a),observe(case,a)):
        assert x is None or x==y
def read(files):
    return [dict(t=int(x['timestamp']),**{k:D(x[k]) for k in ('open','high','low','close','volume')})
      for p in files for x in json.loads(p.read_text())['data']['ohlc']]
s=1538352000
data=sorted(read(p for p in Path('.').glob('trame-btc-native-m1-201810*/*.json') if p.stem not in {'result','repeat'}),key=lambda x:x['t'])
assert [x['t'] for x in data]==list(range(s,s+7200*60,60))
h={x['t']:x for x in read([Path('trame-btc-h1-2018q4/hourly/2018-10.json')])}
cnt=[Counter(),Counter(),Counter()]; tr=[Counter(),Counter()]; delay=[[],[]]
for i in range(120):
    rows=data[60*i:60*(i+1)]
    H=h[rows[0]['t']]
    assert (max(x['high'] for x in rows),min(x['low'] for x in rows),rows[-1]['close'],sum(x['volume'] for x in rows))==tuple(H[k] for k in ('high','low','close','volume'))
    j=next(j for j,r in enumerate(rows) if r['volume'])
    res=observe(rows[j:],rows[j]['open'])
    names=[r[0] if r else 'none' for r in res]
    for k,n in enumerate(names): cnt[k][n]+=1
    for k in range(2):
        a,b=res[0],res[k+1]
        tr[k][names[0]+'→'+names[k+1]]+=1
        if a and b and a[0]==b[0]:
            assert a[1]<=b[1]
            delay[k].append(b[1]-a[1])
print(json.dumps(dict(counts=cnt,contact_to=tr,same_sign_latency_min=[dict(n=len(d),median=statistics.median(d),max=max(d)) for d in delay]),ensure_ascii=False,sort_keys=True))
