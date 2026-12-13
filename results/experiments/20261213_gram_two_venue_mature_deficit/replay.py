from itertools import product,combinations
from functools import lru_cache
from collections import Counter
import json

WORDS=list(product((-1,0,1),repeat=4))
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
    A={i for i,(u,_) in enumerate(a) if kind==1 or u<t}
    B={i for i,(u,_) in enumerate(b) if kind==1 or u<t}
    E=[{j for j,(v,y) in enumerate(b) if x==y and (kind==2 or abs(u-v)<=1)} for u,x in a]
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

tot=Counter();seen={};collision=None;orient=Counter();lead=Counter()
for a,b in product(WORDS,repeat=2):
    k,e,c=(first(a,b,i) for i in range(3))
    tot["mature_closed"]+=k is not None
    tot["eager_closed"]+=e is not None
    tot["count_closed"]+=c is not None
    tot["eager_not_mature"]+=e is not None and k is None
    tot["count_not_mature"]+=c is not None and k is None
    tot["mature_not_count"]+=k is not None and c is None
    tot["eager_incompatible"]+=k!=e
    tot["count_incompatible"]+=k!=c
    orient[str(k[1]) if k else "open"]+=1
    if e and k:lead[k[0]-e[0]]+=1
    for t in range(4):
        p=first(a[:t+1],b[:t+1],0)
        assert p==(k if k is not None and k[0]<=t else None)
        if c and c[0]<=t or k and k[0]<t:continue
        h=tuple(sum(x==sgn for x in xs) for xs in (a[:t+1],b[:t+1],a[:t],b[:t]) for sgn in (-1,1))
        key=(t,h)
        z=at(a[:t+1],b[:t+1],t,0)
        if key in seen and seen[key][0]!=z and not collision:
            collision=dict(t=t,histogram=h,first=seen[key],second=(z,a[:t+1],b[:t+1]))
        seen.setdefault(key,(z,a[:t+1],b[:t+1]))

print(json.dumps(dict(words=3**8,counts=tot,orientation=orient,eager_lead=lead,collision=collision,exact_subproblems=EXACT),indent=2))
