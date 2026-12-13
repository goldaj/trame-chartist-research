from datetime import datetime
from collections import Counter
from decimal import Decimal
from pathlib import Path
import hashlib,json,statistics,sys,re
PINS=['0f1c1ee295a2e018bb02269f7576a756c26c8f09f270ec34d98d618d2fe76ffa','e8c2689369ee09cfb1132496ff4e64b6e0ef2f0d06dac71465e365f19662666b']
def stamp(x):
    m=re.fullmatch(r'(.*)\.(\d{1,9})Z',x)
    return int(datetime.fromisoformat(m[1]+'+00:00').timestamp())*10**9+int(m[2].ljust(9,'0'))
def bar(x):
    return [min(x),statistics.median(x),max(x)] if x else None
MODES={'floor':lambda t,u:t//1000==u//1000,'rounded':lambda t,u:(t+500)//1000==u//1000,'tol':lambda t,u:abs(t-u)<=1000,'ignore_time':lambda t,u:True}
def pairs(P,V,mode):
    E=[(i,j) for i,(p,t) in enumerate(P) for j,(k,s,u) in enumerate(V) if p==k and MODES[mode](t,s)]
    l=Counter(i for i,j in E);r=Counter(j for i,j in E)
    found=[(P[i][1],V[j][1],V[j][2]) for i,j in E if l[i]==r[j]==1]
    return dict(unique=len(found),missing=len(P)-len(l),ambiguous_left=len(l)-len(found),ambiguous_right=len(r)-len(found),
      market_delta_ns=bar([b-a for a,b,c in found]),market_abs_max=max((abs(b-a) for a,b,c in found),default=None),
      receipt_delta_ns=bar([c-a for a,b,c in found]),minute_crossings=sum(a//60000000000!=c//60000000000 for a,b,c in found))
assert MODES['rounded'](1500,2000) and not MODES['floor'](1500,2000)
assert pairs([(1,999),(1,1000)],[(1,1000,1001)],'tol')['ambiguous_left']==2
def run(a,b):
    a,b=[Path(x).read_bytes() for x in (a,b)]
    assert [hashlib.sha256(x).hexdigest() for x in (a,b)]==PINS
    d=json.loads(a)
    assert not d['error']
    P=[((Decimal(x['price']),Decimal(x['quantity'])),stamp(x['trade_ts'])) for x in d['result']['trades']]
    V=[]; digits=Counter()
    for line in b.decode().splitlines():
        if not line:continue
        s,j=line.split(' ',1); rec=stamp(s);x=json.loads(j)
        if isinstance(x,dict):continue
        assert x[-2:]==['trade','XBT/USD']
        for p,q,t,*_ in x[1]:
            V.append(((Decimal(p),Decimal(q)),int(Decimal(t)*10**9),rec))
            digits[len(t.partition('.')[2])]+=1
    print(json.dumps(dict(collector_fractional_digits=digits,alignment={m:pairs(P,V,m) for m in MODES}),indent=2))
if __name__=='__main__':run(*sys.argv[1:])
