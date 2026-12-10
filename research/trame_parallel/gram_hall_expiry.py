"""A sound causal early-stop certificate for bounded matching."""
from itertools import product
from random import Random
from collections import Counter
import json
from research.trame_parallel.gram_hall_deficit import edges,maximum

def detect(b,w,k):
    u,v,g=edges(b,w,k)
    m=maximum(g)
    debt=len(u)+len(v)-2*m>8-k
    left=[gi for i,gi in zip(u,g) if k-i>4]
    right=[tuple(i for i,gi in zip(u,g) if j in gi) for j in v if k-j>4]
    expired=maximum(left)<len(left) or maximum(right)<len(right)
    return debt,expired

def done(b,w,k):
    u,v,g=edges(b,w,k)
    return len(u)>=2 and len(u)==len(v)==maximum(g)

def main():
    a=[*product(range(-3,4),range(2))]
    rng=Random(20261210); c=Counter();witness=None
    for _ in range(768):
        b,w=map(tuple,zip(*(rng.choice(a) for i in range(6))))
        if any(done(b,w,k) for k in (4,5,6)):continue
        debt,expiry=detect(b,w,6)
        feasible=False
        for n in (1,2):
            for z in product(a,repeat=n):
                p,q=map(tuple,zip(*z))
                if done(b+p,w+q,6+n):
                    feasible=True;break
            if feasible:break
        assert not feasible or not (debt or expiry)
        c["not_closed"]+=1;c["impossible"]+=not feasible;c["certified"]+=debt or expiry
        c["budget"]+=debt;c["expired"]+=expiry;c["expired_only"]+=expiry and not debt
        if expiry and not debt and witness is None:witness=[b,w]
    assert witness
    print(json.dumps(dict(counts=c,witness=witness),indent=2,sort_keys=True))
if __name__=="__main__":main()
