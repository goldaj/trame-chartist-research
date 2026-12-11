"""Audit growth bound under an extra priority-constrained BST node."""
import json,sys,numpy as np
from pathlib import Path
from functools import lru_cache
from collections import Counter
from itertools import product
from research.token_grammar import priority_tree_height_h1_1164 as h,priority_tree_height_d1_1064 as d
@lru_cache(None)
def depth(w):
    if not w:return 0
    return min(1+max(depth(w[:j]),depth(w[j+1:])) for j,y in enumerate(w) if y==max(w))
def fixture():
    bounds=Counter()
    for n in range(1,8):
        for p in product(range(3),repeat=n):
            f=depth(p)
            for i in range(n+1):
                for v in range(3):
                    a=depth(p[:i]+(v,)+p[i:])-f
                    assert a<=1
                    bounds[a]+=1
    return dict(growth=dict(bounds),n=sum(bounds.values()))
def market(m,p,unit,offset,n):
    with np.load(p,allow_pickle=False) as x:
        t,y,prior=x["t"],x["y"],x["prior"]
        assert len(t)==n and np.all(t<1640995200)
        ht,hx=m.read("H1",Path("input"),m.tr.H1)
        out,mask,active=m.make(ht,hx,t-offset*unit)
        assert np.all(mask)
        greedy=out["eligible"][:,-4]>0
        def compare(p,q,sel):
            a=x[p]>prior;b=x[q]>prior
            flip=(a!=b)&sel
            return dict(changed=int(flip.sum()),repaired=int((flip&(a==y)).sum()),created=int((flip&(a!=y)).sum()),max_probability_difference=float(np.abs(x[p][sel]-x[q][sel]).max()))
        assert np.all(np.rint(out["front"][active,-4]*h.W)==5)
        return dict(n=len(t),active=int(active.sum()),greedy=int(greedy.sum()),greedy_only=int((greedy&~active).sum()),opt_only=int((active&~greedy).sum()),
            global_all=compare("cross","duration_long",mask),route_all=compare("route_front","route_duration",mask))
s=sys.argv[1]
print(json.dumps(dict(fixture=fixture(),H1=market(h,"experiments-local/priority_tree_height_h1_1164/"+s+"/private_predictions.npz",3600,3,43800),D1=market(d,"experiments-local/priority_tree_height_d1_1064/"+s+"/private_predictions.npz",86400,2,1826)),indent=2,sort_keys=True))
