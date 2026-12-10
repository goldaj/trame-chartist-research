"""A partial-order witness for a collapsed two-event concordance update."""
from itertools import product,combinations_with_replacement
from research.trame_parallel.valid_decouple_alias import det,majority
import json

def add(x,i):
    return tuple(v+(i==k) for k,v in enumerate(x))

def route(x,i,j):
    y=add(x,i);z=add(y,j)
    a,b,c=map(det,(x,y,z))
    return dict(table=x,intermediate=y,terminal=z,determinants=(a,b,c),
                direct=any(p*q<0 for p,q in ((a,b),(b,c))),
                neutral=(a*c<0 and b==0))

def audit():
    unstable=Counter()
    count=0;fixtures={}
    for x in sorted(product(range(9),repeat=4),key=lambda x:(sum(x),x)):
        for i,j in combinations_with_replacement(range(4),2):
            a,b=route(x,i,j),route(x,j,i)
            assert a["terminal"]==b["terminal"]
            if det(x)*det(a["terminal"])>=0:continue
            count+=1
            r=int(a["direct"])+int(b["direct"])
            g=all(a*b>0 for a,b in zip(majority(x),majority(a["terminal"])))
            unstable[f"strict_paths_{r};margin_guard_{g}"]+=1
            if r==1:
                volatile=[a,b]
                fixtures.setdefault("order_changes_direct_vs_neutral",volatile)
            if not g:
                fixtures.setdefault("two_step_margin_guard_not_automatic",[a,b])
    assert len(fixtures)==2
    return dict(initial_cells_0_to_8=True,strict_batch_flips=count,groups=unstable,examples=fixtures)

from collections import Counter
if __name__=="__main__":
    print(json.dumps(audit(),sort_keys=True,indent=2))
