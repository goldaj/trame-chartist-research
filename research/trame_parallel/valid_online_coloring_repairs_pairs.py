"""Paired forecast audit of the frozen interval-coloring repairs; no fit."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
def compare(path,n):
    with np.load(path,allow_pickle=False) as d:
        assert len(d["t"])==n and np.all(d["t"]<1640995200)
        assert np.all(np.diff(d['t'])>0)
        y=d["y"].astype(bool); p=d["prior"]; a=d["cross"]>p
        out={}
        for key in ["base","matched_long","duration_long","nofix_long","nofix_short","nofix_early"]:
            b=d[key]>p
            out[key]={"changes":int(np.count_nonzero(a!=b)),"corrected":int(((a==y)&(b!=y)).sum()),"new_errors":int(((a!=y)&(b==y)).sum())}
            assert out[key]["changes"]==out[key]["corrected"]+out[key]["new_errors"]
        shifts={}
        for name,key in (("primary","cross"),("short","front_short"),("early","front_early")):
            other="nofix_"+("long" if name=="primary" else name)
            shifts[name]={"sign_changes":int(((d[key]>p)!=(d[other]>p)).sum()),"max_abs_probability_shift":float(np.abs(d[key]-d[other]).max())}
        out["paired_periods"]=shifts
    return out
if __name__=="__main__":
    print(json.dumps({"H1":compare(sys.argv[1],43800),"D1":compare(sys.argv[2],1826)},sort_keys=True,indent=2))
