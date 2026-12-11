"""Audit the fixed unit margin at joint infeasibility."""
import json,sys,numpy as np
from pathlib import Path
from functools import lru_cache
from collections import Counter
from itertools import product
from research.token_grammar import pair_claims_h1_1165 as h,pair_claims_d1_1065 as d
def fixture():
    w=(np.arange(4**h.W)[:,None]>>np.arange(0,2*h.W,2))%4
    f,b,s,p,g=h.cuts(w&1,w>>1)
    assert np.all(p[f>0]==1)
    return dict(n=len(w),active=int((f>0).sum()),gap_one=int((p==1).sum()),budget=dict(Counter(map(int,b[f>0]))),tight=dict(Counter(map(int,s[f>0]))))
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
        assert np.all(np.rint(out["front"][active,-1]*h.W)==1)
        return dict(n=len(t),active=int(active.sum()),greedy=int(greedy.sum()),greedy_only=int((greedy&~active).sum()),opt_only=int((active&~greedy).sum()),
            global_all=compare("cross","masked_long",mask),route_all=compare("route_front","route_masked",mask),route_v_duration=compare("route_front","route_duration",mask))
s=sys.argv[1]
print(json.dumps(dict(fixture=fixture(),H1=market(h,"experiments-local/pair_claims_h1_1165/"+s+"/private_predictions.npz",3600,3,43800),D1=market(d,"experiments-local/pair_claims_d1_1065/"+s+"/private_predictions.npz",86400,2,1826)),indent=2,sort_keys=True))

