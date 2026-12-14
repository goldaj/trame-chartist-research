from itertools import combinations_with_replacement,permutations
from collections import Counter
from functools import lru_cache
import json
def side(x):return 1 if x>=2 else (-1 if x<=-2 else 0)
@lru_cache(None)
def possible(s,w):
    if side(s):return frozenset([side(s)])
    if not w:return frozenset([0])
    R=set()
    for i,x in enumerate(w):
        if i and x==w[i-1]:continue
        R.update(possible(s+x,w[:i]+w[i+1:]))
    return frozenset(R)
def path(s,w):
    for x in w:
        s+=x
        if side(s):return side(s)
    return 0
def run():
    C=Counter();E={}
    for s in (-1,0,1):
        for n in range(1,6):
            for w in combinations_with_replacement((-3,-2,-1,1,2,3),n):
                a=possible(s,w)
                assert a=={path(s,v) for v in set(permutations(w))}
                at=side(s+sum(w))
                extremes={path(s,w),path(s,w[::-1])}
                if at:assert 0 not in a and at in a
                C['cases']+=1
                C['atomic_emits']+=bool(at)
                C['atomic_direction_ambiguous']+=bool(at) and len(a)>1
                C['atomic_inside_possible_cross']+=not at and a!={0}
                C['atomic_inside_certain_cross']+=not at and 0 not in a
                C['two_orders_incomplete']+=extremes!=a
                if at and len(a)>1:E.setdefault('atomic_not_first_guarantee',(s,w,at,sorted(a)))
                if not at and 0 not in a:E.setdefault('hidden_certain',(s,w,at,sorted(a)))
                if len(extremes)<len(a):E.setdefault('extremes_incomplete',(s,w,sorted(extremes),sorted(a)))
    return dict(counts=C,examples=E)
if __name__=='__main__':print(json.dumps(run(),indent=2))
