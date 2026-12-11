"""VALID: bound a correction restricted to existing strict compromise markers."""
import json,sys
from pathlib import Path
import numpy as np
from research.token_grammar import cancelled_lobes_h1_1143 as h,cancelled_lobes_d1_1043 as d
def score(y,a):return float((np.mean(a[y])+np.mean(~a[~y]))/2)
def one(m,folder,n,offset):
    with np.load(f"experiments-local/{folder}/{sys.argv[1]}/private_predictions.npz",allow_pickle=False) as z:
        t,y,p,q=[z[k] for k in ("t","y","prior","base")]
        assert len(t)==n and np.max(t)<1640995200
        y=y.astype(bool);base=q>p;candidate=z["cross"]>p;masked=z["duration_long"]>p
        ht,hx=m.read("H1",Path("input"),m.tr.H1)
        M,ok,close=m.make(ht,hx,t-offset);assert np.all(ok)
        bit=M["neutral"][:,-4]>0;assert np.all(~close|bit)
        out={}
        for name,keep in (("neutral",bit),("lobes",close)):
            perfect=np.where(keep,y,base)
            out[name]=dict(mask=int(keep.sum()),oracle_ba=score(y,perfect),repairable=int((keep&(base!=y)).sum()))
        f=candidate!=masked
        out["changed_with_field"]=dict(inside=int((f&bit).sum()),outside=int((f&~bit).sum()),base_ba=score(y,base))
        return out
print(json.dumps(dict(H1=one(h,"cancelled_lobes_h1_1143",43800,3*3600),D1=one(d,"cancelled_lobes_d1_1043",1826,2*86400)),sort_keys=True,indent=2))

