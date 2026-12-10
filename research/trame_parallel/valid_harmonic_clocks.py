"""Quantify changes when neutral hours count versus when they are skipped."""
from collections import Counter
from itertools import product
from research.trame_parallel.gram_harmonic_roots import first
import json

def audit():
    c=Counter();examples={}
    for x in product((-1,0,1),repeat=9):
        phys=first(x)[-1]
        assert (first((0,)+x)[-1])==(phys+1 if phys else 0)
        active=[(i,k) for i,k in enumerate(x,1) if k]
        assert len(active)<=len(x)
        rank=first([v for _,v in active])[-1]
        evt=active[rank-1][0] if rank else 0
        if not (phys or evt):key="both_open"
        elif not phys:key="event_only"
        elif not evt:key="clock_only"
        elif phys==evt:key="same_closed"
        else:key="both_displace"
        c[key]+=1;examples.setdefault(key,x)
    assert c.total()==3**9 and c["event_only"] and c["clock_only"]
    return dict(counts=c,witnesses={k:examples[k] for k in ("event_only","clock_only","both_displace") if k in examples})
if __name__=="__main__":
    print(json.dumps(audit(),sort_keys=True,indent=2))
