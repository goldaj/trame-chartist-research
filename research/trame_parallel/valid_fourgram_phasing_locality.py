"""Measure which frozen corrections occur on a Kendall boundary."""
from pathlib import Path
import json,sys,numpy as np
from research.token_grammar import reversal_flux_phasing_h1_1127 as h
from research.token_grammar import reversal_flux_phasing_d1_1027 as d

def one(m,path,offset,n):
    with np.load(path,allow_pickle=False) as x:
        t,y,p=x["t"],x["y"],x["prior"];assert len(t)==n and np.all(t<1640995200)
        ht,hx=m.read("H1",Path("input"),m.tr.H1)
        _,complete,active=m.make(ht,hx,t-offset)
        assert np.all(complete)
        result={}
        for arm in ("base","duration_long","nophase_long","onset_only_long","span_only_long"):
            a=x["cross"]>p;b=x[arm]>p
            out={}
            for name,keep in (("open",~active),("closed",active)):
                flip=(a!=b)&keep
                out[name]=dict(n=int(keep.sum()),changed=int(flip.sum()),repaired=int((flip&(a==y)).sum()),created=int((flip&(a!=y)).sum()),max_probability_difference=float(np.abs(x["cross"][keep]-x[arm][keep]).max()))
            result[arm]=out
    return result

s=sys.argv[1]
print(json.dumps(dict(H1=one(h,"experiments-local/reversal_flux_phasing_h1_1127/"+s+"/private_predictions.npz",3*3600,43800),D1=one(d,"experiments-local/reversal_flux_phasing_d1_1027/"+s+"/private_predictions.npz",2*86400,1826)),indent=2,sort_keys=True))

