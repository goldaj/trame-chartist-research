"""Paired forecast audit of the frozen consensus passes; no fit."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
def compare(path,n):
    with np.load(path,allow_pickle=False) as d:
        assert len(d["t"])==n and np.all(d["t"]<1640995200)
        y=d["y"].astype(bool); p=d["prior"]; a=d["cross"]>p
        out={}
        for key in ["base","matched_long","duration_long","rotated_long","histogram_long","triangle_long","local_veto_long"]:
            b=d[key]>p
            out[key]={"changes":int(np.count_nonzero(a!=b)),"corrected":int(((a==y)&(b!=y)).sum()),"new_errors":int(((a!=y)&(b==y)).sum())}
            assert out[key]["changes"]==out[key]["corrected"]+out[key]["new_errors"]
        key="matched_long"
        b=d[key]>p; ref=d["base"]>p
        out["matched_vs_base"]={"changes":int((b!=ref).sum()),"corrected":int(((b==y)&(ref!=y)).sum()),"new_errors":int(((b!=y)&(ref==y)).sum())}
    return out
if __name__=="__main__":
    print(json.dumps({"H1":compare(sys.argv[1],43800),"D1":compare(sys.argv[2],1826)},sort_keys=True,indent=2))
