from decimal import Decimal as D
from pathlib import Path
from collections import Counter
import json

def read(files):
    for p in files:
        x=json.loads(p.read_bytes())['data']
        assert x['pair']=='BTC/USD'
        for r in x['ohlc']:
            yield int(r['timestamp']),tuple(D(r[k]) for k in ('open','high','low','close','volume'))

def project(x):
    first=next((v for v in x if v),0)
    return 6 if first==3 else 1<<first

M=sorted(read(p for p in Path('.').glob('trame-btc-native-m1-201810*/*.json') if p.stem not in {'result','repeat'}))
s=1538352000
assert [t for t,q in M]==list(range(s,s+7200*60,60))
H=dict(read([Path('trame-btc-h1-2018q4/hourly/2018-10.json')]))
C=Counter(masks=0,free_ambiguous=0,parent_ambiguous=0,parent_resolved=0,contradictions=0,full_double_uncertain=0,full_none=0)
for i in range(120):
    raw=[x[1] for x in M[60*i:60*(i+1)]]
    o,hi,lo,c,v=H[s+i*3600]
    assert (hi,lo,c,v)==(max(x[1] for x in raw),min(x[2] for x in raw),raw[-1][3],sum(x[4] for x in raw))
    up,down=o*D('1.002'),o*D('0.998')
    def hit(a,b):return int(a>=up)+2*int(b<=down)
    x=[hit(r[1],r[2]) for r in raw]
    parent=hit(hi,lo);truth=project(x)
    C['full_double_uncertain']+=truth==6;C['full_none']+=truth==1
    for j in range(60):
        free=bounded=0
        for z in range(4):
            q=x[:j]+[z]+x[j+1:]
            s2=0
            for v2 in q:s2|=v2
            s1=project(q); free|=s1
            if s2==parent:bounded|=s1
        C['contradictions']+=bounded&truth!=truth
        C['masks']+=1
        C['free_ambiguous']+=free.bit_count()>1
        C['parent_ambiguous']+=bounded.bit_count()>1
        C['parent_resolved']+=free.bit_count()>1 and bounded.bit_count()==1
assert C['masks']==7200 and C['contradictions']==0
print(json.dumps(C,sort_keys=True))
