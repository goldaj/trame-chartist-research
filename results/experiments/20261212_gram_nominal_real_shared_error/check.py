import csv,json,sys
from hashlib import sha256
from pathlib import Path
from decimal import Decimal
from collections import Counter
def classify(lo,hi):
    return int(lo>0)-int(hi<0)
def exact(n,r):
    a,b=n-1,n+1;c,d=r-1,r+1
    vals=[x*(2*y-x) for x in (a,b) for y in (c,d)]
    vals.extend(y*y for y in (c,d) if a<=y<=b)
    z=classify(min(vals),max(vals))
    fast=classify(a,b)*classify(2*c-b,2*d-a)
    assert z==fast
    return z
def naive(n,r):
    ab=lambda c,h:(max(0,abs(c)-h),abs(c)+h)
    l,u=ab(r,1);a,b=ab(n-r,2)
    return classify(l-b,u-a)
def check(rows):
    x=Counter()
    for n,r in rows:
        a,b=exact(n,r),naive(n,r)
        assert not b or a==b
        x['n']+=1
        x['exact_real']+=a==1;x['exact_compensation']+=a==-1
        x['naive_real']+=b==1;x['naive_compensation']+=b==-1
        x['recovered']+=bool(a and not b)
        z=classify(n*(2*r-n),n*(2*r-n))
        x['naive_point_nonzero']+=bool(z)
        x['point_nonzero_but_uncertain']+=bool(z and not a)
    return dict(x)
if __name__=='__main__':
    raw=Path(sys.argv[1]).read_bytes()
    assert sha256(raw).hexdigest()=='d1111ffb985ea76a3291f0f006cca652c8f8126811e932182b507e2ce86f695d'
    rows=list(csv.DictReader(raw.decode('utf-8-sig').splitlines()))
    values=[tuple(int(100*Decimal(r[f'{kind}_hs_cmt_10yr'])) for kind in ('nominal','real')) for r in rows]
    print(json.dumps(dict(fixture=check((n,r) for n in range(-30,31) for r in range(-30,31)),
        official=check((n1-n0,r1-r0) for (n0,r0),(n1,r1) in zip(values,values[1:]))),indent=2))
