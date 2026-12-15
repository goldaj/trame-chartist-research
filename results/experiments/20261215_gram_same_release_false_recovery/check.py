from itertools import product,accumulate
from collections import Counter
import json

def parse(w):
    s=0;arm=False;r=[]
    for i,x in enumerate(w,1):
        s+=x
        if arm and s==0:
            r.append(i);arm=False
        elif not arm and abs(s)>=2:
            arm=True
    return tuple(r)
assert parse([2,-2])==(2,) and parse([0])==()
assert parse([2,-2,2,-2])==(2,4) and parse([0,2,-2])==(3,)
out={}
for width in [(3,3),(2,2,2),(1,)*6]:
    C=Counter();edges=(0,*accumulate(width));ends=edges[1:]
    for w in product(range(-2,3),repeat=6):
        w1=tuple(sum(w[a:b]) for a,b in zip(edges,ends))
        assert sum(w)==sum(w1)
        H=set(parse(w));I={ends[k-1] for k in parse(w1)}
        C["cases"]+=1
        C["historical_events"]+=len(H)
        C["information_events"]+=len(I)
        C["shared_boundary"]+=len(I&H)
        C["historical_inside_release"]+=sum(x not in ends for x in H)
        C["historical_only_at_boundary"]+=sum(x in ends for x in H-I)
        C["information_only"]+=len(I-H)
        C["hist_only_paths"]+=bool(H and not I)
        C["info_only_paths"]+=bool(I and not H)
        C["multiplicity_loss"]+=len(H)>len(I)
        for j,k in enumerate(ends,1):
            assert parse(w[:k])==tuple(sorted(x for x in H if x<=k))
            assert {ends[v-1] for v in parse(w1[:j])}=={x for x in I if x<=k}
            C["prefix_checks"]+=2
    assert C["information_only"]+C["shared_boundary"]==C["information_events"]
    assert C["historical_inside_release"]+C["historical_only_at_boundary"]+C["shared_boundary"]==C["historical_events"]
    out[str(width)]=dict(C)
print(json.dumps(out,indent=2))
