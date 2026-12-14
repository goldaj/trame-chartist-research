from itertools import product,accumulate
from collections import Counter
import json
def scan(x):
    first=last=0
    for i,v in enumerate(x):
        if not first and abs(v)==2:first=v
        elif first and not last and v==-first:last=v
        elif last and v==0:return i,last//2
def direct(x):
    try:
        a=next(i for i,v in enumerate(x) if abs(v)==2)
        b=x.index(-x[a],a+1)
        return x.index(0,b+1),x[b]//2
    except (StopIteration,ValueError):
        return None
def run():
    residual={};W={};collide=None;latest=None
    for p in product((-1,0,1),repeat=9):
        x=(0,*accumulate(p));D=direct(x)
        for t in range(1,len(x)+1):
            z=scan(x[:t]);assert z==direct(x[:t])==(D if D and D[0]<t else None)
        first=next((v for v in x if abs(v)==2),0)
        sig=(x[-1],min(x),max(x),first,tuple(sorted(Counter(zip(x,x[1:])).items())),tuple(sorted(Counter(p).items())))
        old=W.setdefault(sig,(x,D))
        if (old[1] is None)!=(D is None) and collide is None:collide=[old,[x,D]]
        if D and old[1] and D[0]!=old[1][0] and latest is None:latest=[old,[x,D]]
        residual[D]=residual.get(D,0)+1
    assert collide is not None
    return dict(paths=3**9,prefixes=10*3**9,emits=3**9-residual[None],witness_classes=len(W),example=collide,different_emission_time=latest,counts={str(k):v for k,v in residual.items()})
if __name__=='__main__':print(json.dumps(run(),indent=2))
