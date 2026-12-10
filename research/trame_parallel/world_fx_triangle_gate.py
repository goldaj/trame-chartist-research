"""Audit an abstention guard under symmetric observed FX clock scenarios."""
from collections import Counter
import math,json,sys
from hashlib import sha256
from pathlib import Path
from research.trame_parallel.world_fx_triangle_clock import PIN,stamp

def audit(rows):
    x=[{k:stamp(row,rows[i-1][1],k) for k in ("sync","chf","eur")}
       for i,(_,row) in enumerate(rows)]
    out={}
    sym=lambda v:int(v>.0005)-int(v<-.0005)
    for lag in (1,5,20):
        c=Counter()
        for i,(s,row) in enumerate(rows):
            if s<"2020-01-01" or i<=lag:continue
            u,v=x[i],x[i-lag]
            real,left,right=(u[k]-v[k] for k in ("sync","chf","eur"))
            assert abs((left+right)*.5-real)<1e-14
            sigma,ls,rs=map(sym,(real,left,right))
            c["n"]+=1
            keep=ls==rs
            c["accepted"]+=keep
            c["accepted_neutral"]+=keep and sigma==0
            c["rejected_neutral"]+=not keep and sigma==0
            c["accepted_error"]+=keep and ls!=sigma
            c["one_leg_left_error"]+=ls!=sigma
            c["one_leg_right_error"]+=rs!=sigma
            if keep:assert ls==sigma
        out[lag]=dict(c)
    return out
if __name__=="__main__":
    raw=Path(sys.argv[1]).read_bytes();assert sha256(raw).hexdigest()==PIN
    out=[]
    for o in json.loads(raw)["observations"]:
        d=o["d"];assert "2017-05-01"<=d<="2021-12-31"
        x=tuple(float(o[k]["v"]) for k in ("FXUSDCAD","FXCHFCAD","FXEURCAD"))
        assert all(v>0 for v in x) and (not out or d>out[-1][0]);out.append((d,x))
    print(json.dumps(dict(metrics=audit(out),pin=PIN),sort_keys=True,indent=2))
