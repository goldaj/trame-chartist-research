from itertools import product,combinations
from functools import lru_cache
from collections import Counter
import json

WORDS=list(product((0,1,2),repeat=4))
def hall(ids,E):
    for k in range(1,len(ids)+1):
        for S in combinations(ids,k):
            if len(set().union(*(E[i] for i in S)))<k:return False
    return True
EXACT=0
def exact(A,B,E):
    global EXACT
    EXACT+=1
    sides=set()
    def f(i,U,M):
        if i==len(E):
            sides.add((A.issubset(M),B.issubset(U)));return
        f(i+1,U,M)
        for j in E[i]-U:f(i+1,U|{j},M|{i})
    f(0,set(),set())
    return ((any(a for a,b in sides),any(b for a,b in sides)),(True,True) in sides)

@lru_cache(maxsize=None)
def at(a,b,t,kind):
    a=[(i,x) for i,x in enumerate(a) if x];b=[(i,x) for i,x in enumerate(b) if x]
    A={i for i,(u,_) in enumerate(a) if u+_<=t}
    B={i for i,(u,_) in enumerate(b) if u+_<=t}
    E=[{j for j,(v,y) in enumerate(b) if (kind==1 or abs(u-v)<=(2 if kind==2 else min(x,y)))} for u,x in a]
    R=[{i for i,s in enumerate(E) if j in s} for j in range(len(b))]
    ok=(hall(A,E),hall(B,R))
    if kind==0:
        probe,joint=exact(A,B,E)
        assert probe==ok and joint==all(ok)
    return (not ok[0])+2*(not ok[1])
def first(a,b,kind):
    for t in range(len(a)):
        side=at(a[:t+1],b[:t+1],t,kind)
        if side:return t,side
    return None


tot=Counter();leads=[Counter(),Counter()]
for a,b in product(WORDS,repeat=2):
    strict,free,uniform=(first(a,b,i) for i in range(3))
    for j,w in enumerate((free,uniform)):
        if w is not None:
            assert strict is not None and strict[0]<=w[0]
            leads[j][w[0]-strict[0]]+=1
        tot[f"w{j}_closed"]+=w is not None
        tot[f"w{j}_missed"]+=strict is not None and w is None
        tot[f"w{j}_different"]+=strict!=w
    tot["strict_closed"]+=strict is not None
    tot["witnesses_different"]+=free!=uniform
    for t in range(4):
        assert first(a[:t+1],b[:t+1],0)==(strict if strict and strict[0]<=t else None)
a=(2,0,0,0);b=(0,0,1,0);c=(0,0,2,0)
def hist(a,b,t):
    return [int(sum(bool(x) for x in z[:t+1])) for z in (a,b)]+[int(sum(i+x<=t for i,x in enumerate(z[:t+1]) if x)) for z in (a,b)]
assert hist(a,b,2)==hist(a,c,2)==[1,1,1,0]
assert first(a,b,0)==(2,1) and first(a,c,0) is None
assert first(a,b,1) is None and first(a,b,2) is None
print(json.dumps(dict(words=3**8,counters=tot,leads=leads,exact_subproblems=EXACT,fixture=[a,b,c]),indent=2))
