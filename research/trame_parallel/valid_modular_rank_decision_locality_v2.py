"""Audit frozen pairs for a modular-rank boundary."""
from pathlib import Path
import json,sys,numpy as np
from research.token_grammar import modular_rank_break_h1_1161 as h
from research.token_grammar import modular_rank_break_d1_1061 as d

def one(m,path,offset,n):
    with np.load(path,allow_pickle=False) as x:
        t,y,p=x["t"],x["y"],x["prior"];assert len(t)==n and np.all(t<1640995200)
        ht,hx=m.read("H1",Path("input"),m.tr.H1)
        _,complete,active=m.make(ht,hx,t-offset)
        assert np.all(complete)
        result={}
        for candidate,arm in [("cross",k) for k in ("base","duration_long","masked_long","best_only_long")]+[(k,"base") for k in ("route_best_only","route_front")]:
            a=x[candidate]>p;b=x[arm]>p
            out={}
            for name,keep in (("open",~active),("closed",active)):
                flip=(a!=b)&keep
                out[name]=dict(n=int(keep.sum()),changed=int(flip.sum()),repaired=int((flip&(a==y)).sum()),created=int((flip&(a!=y)).sum()),max_probability_difference=float(np.abs(x[candidate][keep]-x[arm][keep]).max()))
            result[candidate+"-"+arm]=out
    return result

s=sys.argv[1]
print(json.dumps(dict(H1=one(h,"experiments-local/modular_rank_break_h1_1161/"+s+"/private_predictions.npz",3*3600,43800),D1=one(d,"experiments-local/modular_rank_break_d1_1061/"+s+"/private_predictions.npz",2*86400,1826)),indent=2,sort_keys=True))


