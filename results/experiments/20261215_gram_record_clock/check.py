from itertools import product,accumulate
from collections import defaultdict,Counter
import json
def dates(x,b):
    return next((i for i,y in enumerate(x,1) if b*y>=b*b),0)
def get(x,b):
    u,d=dates(x,b),dates(x,-b)
    q=min([j for j in (u,d) if j],default=0)
    return (q,(1 if q==u else -1) if q else 0)
assert get([2,-2],2)==(1,1) and get([0,-3,3],3)==(2,-1)
def run(b):
    pools={k:defaultdict(Counter) for k in ('ohlc','extrema','halves','approach')}
    for steps in product(range(-2,3),repeat=5):
        x=list(accumulate(steps));path=[0]+x
        h,l=max(path),min(path);base=(h,l,x[-1])
        z=get(x,b)
        sigs=dict(ohlc=base,extrema=base+(path.index(h),path.index(l)),
                halves=base+tuple(max(a)-min(a) for a in (path[:3],path[2:])),
                approach=base+(dates(x,b-1),dates(x,1-b)))
        for k,key in sigs.items():pools[k][key][z]+=1
    out={}
    for k,p in pools.items():
        assert sum(sum(c.values()) for c in p.values())==3125
        out[k]=dict(classes=len(p),
          uncertain_joint=sum(sum(c.values()) for c in p.values() if len(c)>1),
          uncertain_side=sum(sum(c.values()) for c in p.values() if len({s for _,s in c})>1))
    return out
print(json.dumps({b:run(b) for b in (2,3)},indent=2))
