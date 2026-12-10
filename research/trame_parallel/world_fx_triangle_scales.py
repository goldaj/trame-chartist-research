"""Measure whether a longer horizon removes one-leg FX clock errors."""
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
        c=Counter();errors=[]
        for i,(s,row) in enumerate(rows):
            if s<"2020-01-01" or i<=lag:continue
            u,v=x[i],x[i-lag]
            ds=u["sync"]-v["sync"];cs=u["chf"]-v["chf"];es=u["eur"]-v["eur"]
            uf=math.log(rows[i-1][1][0]/row[0]);ui=math.log(rows[i-lag-1][1][0]/rows[i-lag][1][0])
            assert abs((cs-ds)-(uf-ui))<1e-14 and abs((es-ds)-(ui-uf))<1e-14
            c["n"]+=1
            for key,real in (("chf",cs),("eur",es)):
                c[key+"_changed"]+=sym(real)!=sym(ds)
                c[key+"_opposite"]+=sym(real)*sym(ds)<0
            errors.append(abs(cs-ds)*10000)
        errors.sort()
        out[lag]=dict(counts=c,median_clock_error_bp=errors[len(errors)//2])
    return out
if __name__=="__main__":
    raw=Path(sys.argv[1]).read_bytes();assert sha256(raw).hexdigest()==PIN
    out=[]
    for o in json.loads(raw)["observations"]:
        d=o["d"];assert "2017-05-01"<=d<="2021-12-31"
        x=tuple(float(o[k]["v"]) for k in ("FXUSDCAD","FXCHFCAD","FXEURCAD"))
        assert all(v>0 for v in x) and (not out or d>out[-1][0]);out.append((d,x))
    print(json.dumps(dict(metrics=audit(out),pin=PIN),sort_keys=True,indent=2))
