from functools import lru_cache
from itertools import product
from collections import defaultdict, Counter
W=(-2,-1,1,2)
@lru_cache(None)
def possible(s,c):
    out=set()
    for i,x in enumerate(W):
        if not c[i]:continue
        t=s+x
        if abs(t)>=2:out.add(1 if t>0 else -1)
        else:
            q=list(c);q[i]-=1
            out.update(possible(t,tuple(q)))
    return frozenset(out) if out else frozenset({0})
obs=defaultdict(set)
size=0
for start in (-1,0,1):
    for n in range(7):
        for w in product(W,repeat=n):
            s=start;o=0
            for x in w:
                s+=x
                if abs(s)>=2:
                    o=1 if s>0 else -1
                    break
            obs[(start,tuple(w.count(x) for x in W))].add(o)
            size+=1
out=Counter()
for (s,c),issues in obs.items():
    assert possible(s,c)==issues
    assert (1 in issues)==(s+c[2]+2*c[3]>=2)
    assert (-1 in issues)==(s-2*c[0]-c[1]<=-2)
    inside=abs(s+sum(x*n for x,n in zip(W,c)))<2
    out.update(interior=inside,false_open=inside and 0 not in issues,opposite_sides=inside and issues=={-1,1})
assert (size,len(obs),out['interior'],out['false_open'],out['opposite_sides'])==(16383,630,150,3,3)
print(dict(words=size,groups=len(obs),**out))
