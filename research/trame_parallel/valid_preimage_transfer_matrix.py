"""Transfer matrix certificate and frozen prediction locality."""
from pathlib import Path
import numpy as np,json,sys
from itertools import product
from research.token_grammar import preimage_boundary_h1_1170 as h,preimage_boundary_d1_1070 as d
T=np.zeros((2,4,4),int)
for a,b,c in product(range(2),repeat=3):
    T[int(a+b+c>=2),2*a+b,2*b+c]=1
def audit():
    by={}
    for n in range(2,11):
        data=h.P[n];counter=0
        for w in product(range(2),repeat=n):
            m=np.eye(4,dtype=int)
            for x in w:m=m@T[x]
            j=sum(x<<i for i,x in enumerate(w))
            assert m.sum()==data[0][j] and m.trace()==data[1][j]
            counter+=1
        by[n]=counter
    return dict(by=by,n=sum(by.values()))
def one(m,p,unit,offset,n):
    with np.load(Path(p),allow_pickle=False) as x:
        t,y,prior=x["t"],x["y"],x["prior"]
        assert len(t)==n and np.all(t<1640995200)
        ht,hx=m.read("H1",Path("input"),m.tr.H1)
        z,valid,active=m.make(ht,hx,t-offset*unit);assert valid.all()
        eg=z["eligible"][:,-4]>0
        changed=active&eg&(z["eligible"][:,-4]!=z["front"][:,-4])
        def compare(p,q,sel):
            a=x[p]>prior;b=x[q]>prior
            f=(a!=b)&sel
            return dict(repair=int((f&(a==y)).sum()),errors=int((f&(a!=y)).sum()))
        return dict(n=len(t),active=int(active.sum()),only_broad=int((eg&~active).sum()),broad_earlier=int(changed.sum()),
                 global_vs_duration=compare("cross","duration_long",valid),global_without_counts=compare("cross","best_only_long",valid),
                 route_without_counts=compare("route_front","route_best_only",active),route_vs_duration=compare("route_front","route_duration",active))
s=sys.argv[1]
print(json.dumps(dict(fixture=audit(),H1=one(h,"experiments-local/preimage_boundary_h1_1170/"+s+"/private_predictions.npz",3600,3,43800),D1=one(d,"experiments-local/preimage_boundary_d1_1070/"+s+"/private_predictions.npz",86400,2,1826)),indent=2,sort_keys=True))
