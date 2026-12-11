"""When the half-mass field is or is not redundant at its prefix."""
import json,sys,numpy as np
from pathlib import Path
from collections import Counter
from functools import lru_cache
from research.token_grammar import half_mass_fragment_h1_1162 as h,half_mass_fragment_d1_1062 as d
@lru_cache(None)
def dynamic(c):
    w=[k for k,n in enumerate(c,1) for _ in range(n)]
    goal=sum(w)//2
    counts=[1]+[0]*goal
    best=[0]+[len(w)+1]*goal
    for x in w:
        for i in range(goal,x-1,-1):
            counts[i]+=counts[i-x]
            best[i]=min(best[i],best[i-x]+1)
    return best[goal],counts[goal]
def fields(w):
    f,k,b,z,_=h.cuts(w)
    q=np.flatnonzero(f)
    keys={}
    for i in q:
        p=w[i,:f[i]]
        c=tuple(np.bincount(p,minlength=5)[1:].tolist())
        assert (k[i],z[i])==dynamic(c)
        keys.setdefault(c,set()).add(int(b[i]))
    return dict(n=len(w),active=int(len(q)),fragments=dict(Counter(map(int,b[q]))),multiplicity=dict(Counter(map(int,z[q]))),
        histogram_keys=len(keys),histogram_keys_with_multiple_fragment_counts=sum(len(s)>1 for s in keys.values()))
def market(m,p,unit,offset,n):
    with np.load(p,allow_pickle=False) as x:
        t,y,prior=x["t"],x["y"],x["prior"]
        assert len(t)==n and np.all(t<1640995200)
        ht,hx=m.read("H1",Path("input"),m.tr.H1)
        out,mask,active=m.make(ht,hx,t-offset*unit)
        assert np.all(mask)
        z=out["front"]
        def compare(p,q,sel):
            a=x[p]>prior;b=x[q]>prior
            flip=(a!=b)&sel
            return dict(changed=int(flip.sum()),repaired=int((flip&(a==y)).sum()),created=int((flip&(a!=y)).sum()),max_probability_difference=float(np.abs(x[p][sel]-x[q][sel]).max()))
        return dict(n=len(t),active=int(active.sum()),fragments=dict(Counter(map(int,np.rint(z[active,-2]*h.W)))),multiplicity=dict(Counter(map(int,np.rint(z[active,-1]*(1<<h.W))))),
            global_all=compare("cross","masked_long",mask),route_all=compare("route_front","route_masked",mask),route_closed=compare("route_front","route_masked",active))
s=sys.argv[1]
w=1+(np.arange(4**h.W)[:,None]>>np.arange(0,2*h.W,2))%4
print(json.dumps(dict(fixture=fields(w),H1=market(h,"experiments-local/half_mass_fragment_h1_1162/"+s+"/private_predictions.npz",3600,3,43800),D1=market(d,"experiments-local/half_mass_fragment_d1_1062/"+s+"/private_predictions.npz",86400,2,1826)),indent=2,sort_keys=True))
