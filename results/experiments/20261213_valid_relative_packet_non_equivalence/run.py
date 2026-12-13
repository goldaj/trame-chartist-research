import gzip,csv,hashlib,sys,json
from datetime import datetime,timezone
from collections import defaultdict
from decimal import Decimal
from pathlib import Path
from itertools import groupby
UNIT=10**8
def qint(q):
    a=Decimal(q)*UNIT;assert a==int(a);return int(a)
from statistics import median
from fractions import Fraction
def hit(v,f):
    n=g=0
    for t,q in v:
        n+=q;g+=abs(q)
        if g>=f and 3*abs(n)>=2*g:return (t,1 if n>0 else -1)
    return None
assert hit([(0,-9),(1,1),(1,10)],10)==(1,-1)
assert hit([(0,-9),(1,11)],10) is None
def run(f):
    assert hashlib.sha256(Path(f).read_bytes()).hexdigest()=='c5a2c470921b5ea492d2e56f869404abc237224f6af1047716f0d9c9ad8602d6'
    day=int(datetime(2021,7,1,tzinfo=timezone.utc).timestamp())*10**6
    minute=60000000;W=defaultdict(list)
    with gzip.open(f,'rt') as s:
        for x in csv.DictReader(s):
            t=int(x['local_timestamp'])
            if not day<=t<day+1440*minute:continue
            assert x['side'] in ('buy','sell')
            q=qint(x['amount'])*(1 if x['side']=='buy' else -1); assert q
            W[t//minute].append((t,q))
    out=dict(eligible=0,raw_hits=0,compact_hits=0,raw_only=0,compact_only=0,
             both=0,differ_time=0,differ_sign=0)
    gross={m:sum(abs(q) for _,q in v) for m,v in W.items()}
    for m in range(day//minute,day//minute+1440):
        prior=[gross.get(k,0) for k in range(m-5,m)]
        if not all(prior):continue
        f=Fraction(median(prior),2)
        v=sorted(W.get(m,[]),key=lambda x:x[0]);c=[]
        for t,it in groupby(v,key=lambda x:x[0]):
            b=list(it);n=sum(q for _,q in b)
            both=min(q for _,q in b)<0<max(q for _,q in b)
            c.extend(b if both else [(t,n)])
        a,b=hit(v,f),hit(c,f)
        out['eligible']+=1;out['raw_hits']+=a is not None;out['compact_hits']+=b is not None
        out['raw_only']+=a is not None and b is None
        out['compact_only']+=b is not None and a is None
        if a is not None and b is not None:
            out['both']+=1;out['differ_time']+=a[0]!=b[0];out['differ_sign']+=a[1]!=b[1]
    print(json.dumps(out,indent=2))
if __name__=='__main__':run(sys.argv[1])
