"""When a freshness barrier collapses to the slowest clock, and when it does not."""
import itertools,json
from collections import Counter
from research.trame_parallel.gram_async_world_refresh_barrier import refresh
def independent(x):
    prev=-1; latest=[-1,-1]; out=[]
    for t,b in enumerate(x):
        for v in (0,1):
            if b&(1<<v):latest[v]=t
        if min(latest)>prev:
            out.append(t);prev=t
    return tuple(out)
def run():
    counts=Counter();ex=None
    for x in itertools.product(range(4),repeat=7):
        a,b=([i for i,k in enumerate(x) if k&(1<<v)] for v in (0,1))
        z=tuple(r[0] for r in refresh([(i,v,i,0,1) for v,tt in enumerate((a,b)) for i in tt]))
        indep=independent(x);assert z==indep
        enough=bool(b) and all(any(l<t<=r for t in a) for l,r in zip([-1]+b,b))
        if enough:assert z==tuple(b)
        counts["cases"]+=1;counts["condition"]+=enough
        counts["slow_alias"]+=z==tuple(b)
        if b and z!=tuple(b):
            counts["distinct"]+=1
            if ex is None and z:ex=dict(x=x,fast=a,slow=b,joint=z)
    print(json.dumps(dict(metrics=counts,contrast=ex),sort_keys=True,indent=2))
if __name__=="__main__":run()
