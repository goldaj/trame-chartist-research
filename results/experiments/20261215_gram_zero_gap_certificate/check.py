from itertools import product
from collections import Counter
import json

def sgn(x):
    return int(x>0)-int(x<0)

def cert(s,g):
    a,b=sgn(s-g),sgn(s+g)
    return a if a==b else None

c=Counter()
pool={i:{sum(p) for p in product((-1,0,1), repeat=i)} for i in range(7)}
for w in product((-1,0,1,None),repeat=6):
    s=sum(x for x in w if x is not None)
    g=w.count(None)
    a=cert(s,g)
    b=cert(s,g+w.count(0))
    assumed=sgn(s)
    strict={sgn(s+p) for p in pool[g]}
    assert (a is None and len(strict)>1) or strict=={a}
    assert b is None or b==a
    v=w[2:]+w[:2]
    assert cert(sum(x for x in v if x is not None),v.count(None))==a
    c.update(total=1,typed=int(a is not None),merged=int(b is not None),
             new=int(a is not None and b is None),false_zero_fill=int(strict!={assumed}))
assert cert(1,0)==1 and cert(1,1) is None
print(json.dumps(c,indent=2))
