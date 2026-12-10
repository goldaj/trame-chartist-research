"""Exact finite-state closure densities for the synthetic redundant-return parser."""
from collections import Counter
from functools import cache
import json
from research.trame_parallel.gram_return_redundant import reached
arcs=tuple((a,b) for a in range(4) for b in range(4) if a!=b)
ids={a:1<<i for i,a in enumerate(arcs)}

@cache
def cert(m,b):
    if b==0:return False
    s={a for a in arcs if m&ids[a]}
    return reached(s,b,0) and all(reached(s-{a},b,0) for a in s)

def audit():
    active=Counter({(0,0):1});closed=0;out={}
    for k in range(2,25):
        later=Counter();closed*=4
        for (m,a),v in active.items():
            for b in range(4):
                z=m|ids.get((a,b),0)
                if cert(z,b):closed+=v
                else:later[z,b]+=v
        active=later
        all_=4**(k-1)
        assert closed+sum(active.values())==all_
        if k in (7,12,18,24):
            out[k]=dict(words=4*all_,closed=4*closed,share=closed/all_,open_states=len(active))
    assert out[7]["closed"]==48
    return out

if __name__=="__main__":
    print(json.dumps(audit(),sort_keys=True,indent=2))
