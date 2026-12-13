import gzip,csv,hashlib,sys,json
from datetime import datetime,timezone
from collections import defaultdict
from decimal import Decimal
from pathlib import Path
from itertools import groupby
UNIT=10**8
def qint(q):
    a=Decimal(q)*UNIT;assert a==int(a);return int(a)
def hit(v,h):
    n=0
    for t,q in v:
        n+=q
        if abs(n)>=h:return (t,1 if n>0 else -1)
    return None
assert hit([(0,2),(0,-2)],1)==(0,1)
assert hit([(0,0)],1) is None
assert hit([(0,1),(0,1),(1,-2)],2)==hit([(0,2),(1,-2)],2)==(0,1)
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
    out=dict(minutes=1440,nonempty=len(W),trades=0,groups=0,compressed=0,mixed=0,prefix_checks=0,events=[0,0],mismatches=[0,0])
    for m in range(day//minute,day//minute+1440):
        v=sorted(W.get(m,[]),key=lambda x:x[0]);c=[];p=z=0
        out['trades']+=len(v)
        for t,it in groupby(v,key=lambda x:x[0]):
            b=list(it);n=sum(q for _,q in b)
            both=min(q for _,q in b)<0<max(q for _,q in b)
            d=b if both else [(t,n)]
            c.extend(d);out['mixed']+=both;out['groups']+=1
            p+=n;z+=sum(q for _,q in d);assert p==z;out['prefix_checks']+=1
        out['compressed']+=len(c)
        for k,h in enumerate((UNIT//10,UNIT)):
            a,b=hit(v,h),hit(c,h)
            out['events'][k]+=a is not None
            out['mismatches'][k]+=a!=b
    print(json.dumps(out,indent=2))
if __name__=='__main__':run(sys.argv[1])
