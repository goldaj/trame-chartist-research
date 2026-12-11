"""Measure which frozen corrections occur on a Kendall boundary."""
from pathlib import Path
import json,sys,numpy as np
from research.token_grammar import three_way_delete_disagreement_h1_1120 as h
from research.token_grammar import three_way_delete_disagreement_d1_1020 as d

def one(m,path,offset,n):
    with np.load(path,allow_pickle=False) as x:
        t,y,p=x["t"],x["y"],x["prior"];assert len(t)==n and np.all(t<1640995200)
        ht,hx=m.read("H1",Path("input"),m.tr.H1)
        _,complete,active=m.make(ht,hx,t-offset)
        assert np.all(complete)
        result={}
        for arm in ("base","duration_long","nodesc_long","histogram_long","consensus_long"):
            a=x["cross"]>p;b=x[arm]>p
            out={}
            for name,keep in (("open",~active),("closed",active)):
                flip=(a!=b)&keep
                out[name]=dict(n=int(keep.sum()),changed=int(flip.sum()),repaired=int((flip&(a==y)).sum()),created=int((flip&(a!=y)).sum()),max_probability_difference=float(np.abs(x["cross"][keep]-x[arm][keep]).max()))
            result[arm]=out
    return result

s=sys.argv[1]
print(json.dumps(dict(H1=one(h,"experiments-local/three_way_delete_disagreement_h1_1120/"+s+"/private_predictions.npz",3*3600,43800),D1=one(d,"experiments-local/three_way_delete_disagreement_d1_1020/"+s+"/private_predictions.npz",2*86400,1826)),indent=2,sort_keys=True))

