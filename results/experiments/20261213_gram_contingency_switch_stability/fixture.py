from itertools import product
from collections import Counter
import json

def det(t):
    a,b,c,d=t
    return a*d-b*c
def sign(x):return (x>0)-(x<0)
def cert(t):
    x=det(t)
    return sign(x) if abs(x)>sum(t) else 0
def add(t,i,k=1):
    return tuple(x+k*(i==j) for j,x in enumerate(t))
def all_shifts(t):
    for q in (1,-1):
        m=tuple(x+q*z for x,z in zip(t,(1,-1,-1,1)))
        if min(m)>=0:
            assert det(m)-det(t)==q*sum(t)
            yield m
def iterate():
    for n in range(33):
        for a in range(n+1):
            for b in range(n-a+1):
                for c in range(n-a-b+1):
                    yield a,b,c,n-a-b-c
counts=Counter()
minimal={}
unittest={}
for t in iterate():
    o=sign(det(t))
    safe=bool(o) and all(sign(det(w))==o for w in all_shifts(t))
    c=cert(t)
    assert safe==bool(c)
    counts['tables']+=1
    counts['certified']+=safe
    for i in range(4):
        u=add(t,i); du=sign(det(u))
        if o*du==-1:
            counts['strict_reversal_one_add']+=1
            if c*cert(u)==-1:raise AssertionError
        if c:
            for j in range(4):assert c*cert(add(u,j))!=-1
            for k in range(3,9):
                z=add(t,i,k)
                if c*cert(z)==-1:
                    if k not in minimal:minimal[k]=(t,z,det(t),det(z),i)
print(json.dumps(dict(counts=counts,min_start_by_batch=minimal),indent=2,sort_keys=True))
