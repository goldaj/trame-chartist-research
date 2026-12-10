"""Small exact recognition of shuffle squares of a diverse word."""
from itertools import combinations,product
from collections import Counter
import json,random

def naive(w):
    n=len(w)//2
    if len(w)%2 or len(set(w))<2:return False
    for p0 in combinations(range(1,len(w)),n-1):
        p={0,*p0}
        if tuple(x for j,x in enumerate(w) if j in p)==tuple(x for j,x in enumerate(w) if j not in p):
            return True
    return False

def track(w):
    if len(w)%2 or len(set(w))<2 or any(v%2 for v in Counter(w).values()):return False
    pending={()}
    for i,c in enumerate(w):
        nxt=set()
        for q in pending:
            if len(q)<len(w)-i-1:nxt.add(q+(c,))
            if q and q[0]==c:nxt.add(q[1:])
        pending=nxt
        if not pending:return False
    return () in pending

def boundary(w):
    return next((n for n in (6,8,10) if n<=len(w) and track(w[:n])),0)

def main():
    rng=random.Random(20261210)
    words={6:product(range(3),repeat=6),8:product(range(3),repeat=8),
        10:(tuple(rng.randrange(3) for _ in range(10)) for __ in range(512))}
    out={};witness=None
    for n,ws in words.items():
        seen={};h=Counter();b=Counter()
        for w in ws:
            got=track(w)
            assert got==naive(w)
            hit=boundary(w)
            assert not hit or boundary(w[:hit]+(2,2,2,2))==hit
            even=len(set(w))>1 and all(v%2==0 for v in Counter(w).values())
            pair=len(set(w))>1 and w[::2]==w[1::2]
            assert not pair or got
            h.update(["n"]+(["square"] if got else [])+(["histogram_even"] if even else [])+(["fixed_pair"] if pair else []))
            b[hit]+=1
            if even:
                sig=(w[0],w[-1],*(w.count(x) for x in range(3)))
                old=seen.setdefault(sig,(w,got))
                if witness is None and old[1]!=got:witness=[old,(w,got)]
        out[n]=dict(counts=h,first_boundary=b)
    assert witness
    print(json.dumps(dict(by_length=out,witness=witness),sort_keys=True,indent=2))
if __name__=="__main__":main()
