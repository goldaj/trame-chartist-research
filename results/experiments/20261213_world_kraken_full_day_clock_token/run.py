import sys,hashlib,gzip,json,csv
from pathlib import Path
from decimal import Decimal
from collections import defaultdict, Counter
M=60000000; SH='c5a2c470921b5ea492d2e56f869404abc237224f6af1047716f0d9c9ad8602d6'
def hit(rows,H):
    s=0
    for v in rows:
        s+=v
        if abs(s)>=H:return 1 if s>0 else -1
    return 0
assert hit([1,-3],1)==1 and hit([-3,1],1)==-1
def run(path):
    path=Path(path);assert hashlib.sha256(path.read_bytes()).hexdigest()==SH
    market=defaultdict(list);receive=defaultdict(list);sides=Counter();T0=1625097600*10**6
    with gzip.open(path,'rt') as f:
        for i,row in enumerate(csv.DictReader(f)):
            t=int(row['timestamp'])-T0;r=int(row['local_timestamp'])-T0;q=Decimal(row['amount'])*10**8
            assert -1<t<1440*M and -1<r<1440*M and q==q.to_integral_value() and row['side'] in ('buy','sell')
            q=int(q)*(1 if row['side']=='buy' else -1)
            assert q and t<=r
            market[t//M].append((t,i,r,q));receive[r//M].append((r,i,t,q))
            sides[(r,q>0)]+=1
    for x in [market,receive]:
        for v in x.values():v.sort()
    R={};
    for h in (10000000,100000000):
        z={k:(hit([u[-1] for u in market[k]],h),hit([u[-1] for u in receive[k]],h)) for k in range(1440)}
        C=Counter();future=0
        for o in range(1,24):
            end=o*60-5
            w=list(range(end-12,end))
            a=[z[k][0] for k in w];b=[z[k][1] for k in w]
            c=[hit([q for t,i,r,q in market[k] if r<=end*M],h) for k in w]
            future+=sum(r>end*M for k in w for t,i,r,q in market[k])
            C['market_vs_receive']+=a!=b;C['market_before_cutoff_vs_receive']+=c!=b;C['market_vs_market_before_cutoff']+=a!=c
        R[h]=dict(trades_beyond_cutoff=future,words=dict(C),minute_pairs={f'{a}:{b}':v for (a,b),v in sorted(Counter(z.values()).items())})
    t={r for r,g in sides};mixed=sum((r,True) in sides and (r,False) in sides for r in t)
    print(json.dumps(dict(receive_buckets=len(t),mixed_receive_buckets=mixed,thresholds=R),indent=2))
if __name__=='__main__':run(*sys.argv[1:])
