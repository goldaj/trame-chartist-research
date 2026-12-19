import json
from pathlib import Path
from collections import Counter
from decimal import Decimal as D

def read(*parts):
    return [dict(timestamp=int(x['timestamp']), **{k:D(x[k]) for k in ('open','high','low','close','volume')})
            for p in parts for x in json.loads(p.read_text())['data']['ohlc']]

def hit(xs, a):
    hi, lo = a*D('1.002'), a*D('0.998')
    for x in xs:
        up, dn = x['high']>=hi, x['low']<=lo
        if up or dn:
            return 'double' if up and dn else ('up' if up else 'down')
    return 'none'

mins = sorted(read(*(p for p in sorted(Path('.').glob('trame-btc-native-m1-201810*/*.json'))
                              if p.stem not in {'result','repeat'})),key=lambda x:x['timestamp'])
start=1538352000
assert [x['timestamp'] for x in mins]==list(range(start,start+7200*60,60))
hours={x['timestamp']:x for x in read(Path('trame-btc-h1-2018q4/hourly/2018-10.json'))}
pairs=Counter(); inside=Counter(); days=set(); eq=0; outside=0; outside_changed=0; empty=0
for i in range(120):
    seg=mins[i*60:(i+1)*60]
    h=hours[start+i*3600]
    assert (max(x['high'] for x in seg),min(x['low'] for x in seg),seg[-1]['close'],sum(x['volume'] for x in seg)) == tuple(h[k] for k in ('high','low','close','volume'))
    j=next((j for j,x in enumerate(seg) if x['volume']>0),None)
    if i==0: continue
    if j is None: empty+=1; continue
    a,b=hours[start+(i-1)*3600]['close'],seg[j]['open']
    p,q=hit(seg[j:],a),hit(seg[j:],b)
    o=abs(b/a-1)>=D('0.002')
    pairs[p+'→'+q]+=1
    if not o: inside[p+'→'+q]+=1
    outside+=o
    if a==b: eq+=1; assert p==q
    if p!=q: days.add(i//24); outside_changed+=o
print(json.dumps(dict(pairs=pairs,inside=inside,days_changed=len(days),same_anchor=eq,opening_outside=outside,outside_changed=outside_changed,empty=empty),sort_keys=True,ensure_ascii=False))
