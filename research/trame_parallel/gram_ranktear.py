"""Non-separability of the rank permutation of pairs observed so far."""
from itertools import permutations,combinations
from collections import Counter
import json

BAD={(2,4,1,3),(3,1,4,2)}

def standard(x):
    return tuple(1+sum(a<b for a in x) for b in x)

def bad(p):
    for four in combinations(p,4):
        if standard(four) in BAD:return True
    return False

def split(p):
    if len(p)<2:return True
    for i in range(1,len(p)):
        u,v=p[:i],p[i:]
        if (max(u)<min(v) or max(v)<min(u)) and split(u) and split(v):return True
    return False

def scan(pairs):
    seen=[]
    for i,(x,y) in enumerate(pairs,1):
        seen.append((x,y))
        if i>=4 and bad(tuple(v for _,v in sorted(seen))):return i
    return 0

def inv(p):
    return sum(a>b for a,b in combinations(p,2))

def main():
    q=[(3,1),(1,2),(4,3),(2,4)]
    assert scan(q)==4 and scan(q+[(0,0)])==4
    assert scan([(5*x+3,7*y+1) for x,y in q])==4
    total=0;by_n={};witness=None
    for n in range(1,8):
        hist=Counter();seen={}
        for p in permutations(range(1,n+1)):
            a=bad(p);assert a!=split(p)
            t=scan(enumerate(p));assert bool(t)==a
            hist[t]+=1;total+=1
            key=p[0],p[-1],inv(p)
            old=seen.setdefault(key,(p,t))
            if witness is None and bool(old[1])!=bool(t):
                witness=[old,[p,t]]
        by_n[n]=hist
    assert witness
    print(json.dumps(dict(total=total,lengths=by_n,same_endpoints_and_inversions=witness),indent=2))


if __name__=="__main__":
    main()
