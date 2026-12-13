from datetime import datetime
import hashlib,json,sys,re
from pathlib import Path
from decimal import Decimal
from collections import defaultdict,Counter
M=60000000000
def stamp(x):
    m=re.fullmatch(r'(.*)\.(\d{1,9})Z',x)
    return int(datetime.fromisoformat(m[1]+'+00:00').timestamp())*10**9+int(m[2].ljust(9,'0'))
def passage(seq,h):
    tot=0
    for v,z in seq:
        tot+=z
        if abs(tot)>=h:return (v,1 if tot>0 else -1)
    return None
assert passage([(7,20),(7,-20)],10)==(7,1)
assert passage([(7,0)],10) is None
def sums(seq):
    b=defaultdict(int)
    for t,q in seq:b[t]+=q
    return list(b.items())
def run(f):
    b=Path(f).read_bytes()
    assert hashlib.sha256(b).hexdigest()=='e8c2689369ee09cfb1132496ff4e64b6e0ef2f0d06dac71465e365f19662666b'
    events=[]; messages=0
    for line in b.decode().splitlines():
        if not line:continue
        s,j=line.split(' ',1);rec=stamp(s);x=json.loads(j)
        if isinstance(x,dict):continue
        assert x[-2:]==['trade','XBT/USD']
        messages+=1
        for p,q,t,k,*_ in x[1]:
            e=Decimal(t)*10**9;n=Decimal(q)*10**8
            assert e==e.to_integral_value() and n==n.to_integral_value() and k in ('b','s')
            events.append((int(e),rec,len(events),int(n)*(1 if k=='b' else -1)))
    mk=defaultdict(list);rx=defaultdict(list)
    assert all(x[1]<=y[1] for x,y in zip(events,events[1:]))
    for e,r,i,q in sorted(events):mk[e//M].append((e,q))
    for e,r,i,q in events:rx[r//M].append((r,q))
    out={}
    for h in (10000000,100000000):
        z={k:(passage(mk[k],h),passage(rx[k],h),passage(sums(rx[k]),h)) for k in sorted(mk.keys()|rx.keys())}
        delays=[b[0]-a[0] for a,b,c in z.values() if a is not None and b is not None and a[1]==b[1]]
        out[h]=dict(market=sum(a is not None for a,b,c in z.values()),receive=sum(b is not None for a,b,c in z.values()),packet_end=sum(c is not None for a,b,c in z.values()),
         changed_market_receive=sum((a or (0,0))[1]!=(b or (0,0))[1] for a,b,c in z.values()),
         changed_receive_end=sum((b or (0,0))[1]!=(c or (0,0))[1] for a,b,c in z.values()),
         matched_delay_ns=sorted(delays) if len(delays)<=1 else [min(delays),int(__import__('statistics').median(delays)),max(delays)])
    print(json.dumps(dict(events=len(events),messages=messages,observed_rx_minutes=len(rx),max_rx_bucket=max(Counter(r for e,r,i,q in events).values()),
      market_inversions=sum(x[0]>y[0] for x,y in zip(events,events[1:])),market_ties=len(events)-len({e for e,r,i,q in events}),
      minute_switches=sum(e//M!=r//M for e,r,i,q in events),thresholds=out),indent=2))
if __name__=='__main__':run(*sys.argv[1:])
