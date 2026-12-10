"""Stop when integer determinants are jointly primitive."""
from itertools import product,combinations
from random import Random
from math import gcd
from collections import Counter
import json

def det(a,b):
    return a[0]*b[1]-a[1]*b[0]
def cuts(w):
    g=0; prim=unit=rank=0
    for i,b in enumerate(w):
        vals=[abs(det(a,b)) for a in w[:i]]
        if not rank and any(vals):rank=i+1
        if not unit and 1 in vals:unit=i+1
        g=gcd(g,*vals)
        if not prim and g==1:prim=i+1
    return prim,unit,rank

def mod_oracle(w):
    def rank2(p):
        r=[(a%p,b%p) for a,b in w]
        piv=next(((a,b) for a,b in r if (a,b)!=(0,0)),None)
        if piv is None:return False
        return any(v not in {(i*piv[0]%p,i*piv[1]%p) for i in range(p)} for v in r)
    return all(rank2(p) for p in (2,3,5,7))

def main():
    demo=[(2,1),(1,2),(-2,0)]
    assert cuts(demo)==(3,0,2)
    assert sorted(abs(det(a,b)) for a,b in combinations(demo,2))==[2,3,4]
    alphabet=list(product(range(-2,3),repeat=2))
    rng=Random(20261210)
    out={}
    for n,rows in ((3,product(alphabet,repeat=3)),(6,(tuple(rng.choice(alphabet) for _ in range(6)) for __ in range(1024)))):
        c=Counter()
        for w in rows:
            a,b,r=cuts(w)
            assert a==next((i for i in range(2,n+1) if mod_oracle(w[:i])),0)
            assert cuts(tuple((x+3*y,y) for x,y in w))==(a,b,r)
            assert not a or cuts(w[:a]+((1,1),))[0]==a
            c["words"]+=1
            c["primitive"]+=bool(a)
            c["unit_pair"]+=bool(b)
            c["rank_two"]+=bool(r)
            c["primitive_before_unit"]+=bool(a) and (not b or a<b)
        out[n]=c
    print(json.dumps({"counts":out,"example":demo},indent=2,sort_keys=True))
if __name__=="__main__":main()
