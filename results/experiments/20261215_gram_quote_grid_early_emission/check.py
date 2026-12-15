from itertools import product
from collections import Counter
import json
def first(x,k):
    for i,a in enumerate(x,1):
        d=a-x[0]
        if abs(d)>=k:return i,(1 if d>0 else -1)
    return 0,0
A={n:list(product((-1,0,1),repeat=n)) for n in range(1,7)}
out={}
for k in (2,4):
    R=Counter();ex={}
    for q in product((0,1,2),repeat=6):
        Q=tuple(a*3 for a in q);seen=None;dd=None
        n0,s0=first(Q,k)
        for t in range(1,7):
            universe={first(tuple(a+b for a,b in zip(Q,z)),k) for z in A[t]}
            signs={a for _,a in universe}
            if len(signs)==1 and 0 not in signs:
                s=next(iter(signs))
                if seen is None:seen=(t,s)
                else:assert seen[1]==s
            if len(universe)==1 and (0,0) not in universe:
                d,s=next(iter(universe))
                if dd is None:dd=(t,d,s)
                else:assert dd[1:]==(d,s)
        R['direction_cert']+=seen is not None
        R['date_cert']+=dd is not None
        R['central_hit']+=bool(s0)
        R['central_hit_not_direction_cert']+=bool(s0 and seen is None)
        R['central_miss_with_possible_crossing']+=bool(not s0 and any(s for _,s in universe))
        if seen and dd:
            assert seen[0]<=dd[0]
            R['direction_earlier']+=seen[0]<dd[0]
        if seen and s0:
            assert seen[1]==s0
            R['direction_delayed_vs_central']+=seen[0]>n0
            if seen[0]>n0:ex.setdefault('delayed',[q,(n0,s0),seen])
    out[k]=dict(counts=dict(R),example=ex)
print(json.dumps(dict(words=3**6,results=out),indent=2))
