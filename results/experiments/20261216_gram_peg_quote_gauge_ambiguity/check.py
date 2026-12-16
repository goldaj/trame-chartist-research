from itertools import product
from collections import defaultdict
import json
def s(x):return (x>0)-(x<0)
def tok(a,b,c):
    return {"pair":(a-b,), "triangle":(a-b,c-a,c-b), "with_anchor":(a-b,c-a,c-b,c)}
groups=defaultdict(lambda:defaultdict(set))
counts=defaultdict(lambda:defaultdict(int))
for a,b,c in product(range(-4,5),repeat=3):
    ks=tok(a,b,c)
    assert ks["triangle"][2]==ks["triangle"][0]+ks["triangle"][1]
    assert ks["with_anchor"][3]-ks["triangle"][1]==a
    for shift in range(-10,11):
        z=tok(a+shift,b+shift,c+shift)
        assert z["triangle"]==ks["triangle"]
        assert z["with_anchor"][3]==ks["with_anchor"][3]+shift
    for name,k in ks.items():
        groups[name][k].add((s(a),s(b)))
        counts[name][k]+=1
out={}
for name,g in groups.items():
    u=sum(len(v)>1 for v in g.values())
    w=sum(counts[name][k] for k,v in g.items() if len(v)>1)
    multiple=sum(len({x for x,y in v})>1 and len({y for x,y in v})>1 for v in g.values())
    out[name]=dict(vocabulary=len(g),ambiguous_either=u,ambiguous_both=multiple,ambiguous_triplets=w)
assert out["with_anchor"]["ambiguous_either"]==0
assert tok(-2,0,3)["triangle"]==tok(0,2,5)["triangle"]
print(json.dumps(out,indent=2))
