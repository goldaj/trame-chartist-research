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
def compress(v,f,aware):
    c=[];gross=0
    for t,it in groupby(v,key=lambda x:x[0]):
        g=list(it);n=sum(q for _,q in g);mass=sum(abs(q) for _,q in g)
        if min(q for _,q in g)<0<max(q for _,q in g):
            c.extend(g)
        elif aware and gross < f <= gross+mass:
            x=0
            for _,q in g:
                x+=q
                if gross+abs(x)>=f:break
            c.append((t,x))
            if n!=x:c.append((t,n-x))
        else:
            c.append((t,n))
        gross+=mass
    return c
def fixtures():
    from itertools import product
    missed=0
    for q in product((-2,-1,1,2),repeat=6):
        v=list(zip((0,0,1,1,2,2),q))
        for f in (1,2,3,5,8):
            a=hit(v,f)
            assert a==hit(compress(v,f,True),f)
            missed+=a!=hit(compress(v,f,False),f)
    return dict(cases=4096*5,naive_diff=missed)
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
    out=dict(eligible=0,raw_hits=0,naive_hits=0,aware_hits=0,naive_diff=0,aware_diff=0,
             rows_raw=0,rows_naive=0,rows_aware=0,fixtures=fixtures())
    gross={m:sum(abs(q) for _,q in v) for m,v in W.items()}
    for m in range(day//minute,day//minute+1440):
        prior=[gross.get(k,0) for k in range(m-5,m)]
        if not all(prior):continue
        f=Fraction(median(prior),2)
        v=sorted(W.get(m,[]),key=lambda x:x[0])
        b=compress(v,f,False);c=compress(v,f,True)
        x,y,z=hit(v,f),hit(b,f),hit(c,f)
        out['eligible']+=1
        for k,r,p in [('raw',v,x),('naive',b,y),('aware',c,z)]:
            out[k+'_hits']+=p is not None
            out['rows_'+k]+=len(r)
        out['naive_diff']+=x!=y;out['aware_diff']+=x!=z
    print(json.dumps(out,indent=2))
if __name__=='__main__':run(sys.argv[1])
