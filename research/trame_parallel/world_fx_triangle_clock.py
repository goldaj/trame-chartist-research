"""Shared-dollar cancellation breaks if one conversion uses a stale snapshot."""
from datetime import date
from collections import Counter
from hashlib import sha256
from pathlib import Path
import math,json,sys
from research.trame_parallel.world_boc_lag import PIN

def stamp(row,last=None,mode="sync"):
    u,c,e=row
    if mode=="chf":return math.log((last[0]/c)/(u/e))
    if mode=="eur":return math.log((u/c)/(last[0]/e))
    return math.log(e/c)

def audit(rows):
    c=Counter();p=None
    for i,(day,r) in enumerate(rows):
        if i==0:continue
        vs={k:stamp(r,rows[i-1][1],k) for k in ("sync","chf","eur")}
        if p is not None and day>="2020-01-01":
            sym=lambda v:int(v>.0005)-int(v<-.0005)
            t={k:sym(x-p[k]) for k,x in vs.items()}
            g=(date.fromisoformat(day)-date.fromisoformat(rows[i-1][0])).days
            for z in ("all","one" if g==1 else "gap"):
                c[z,"n"]+=1
                for k in ("chf","eur"):
                    c[z,k+"_changes"]+=t[k]!=t["sync"]
                    c[z,k+"_opposite"]+=t[k]*t["sync"]<0
                c[z,"both_changed"]+=t["chf"]!=t["sync"] and t["eur"]!=t["sync"]
        p=vs
    return {z:{k:v for (a,k),v in c.items() if a==z} for z in ("all","one","gap")}

if __name__=="__main__":
    raw=Path(sys.argv[1]).read_bytes();assert sha256(raw).hexdigest()==PIN
    out=[]
    for o in json.loads(raw)["observations"]:
        d=o["d"];assert "2017-05-01"<=d<="2021-12-31"
        x=tuple(float(o[k]["v"]) for k in ("FXUSDCAD","FXCHFCAD","FXEURCAD"))
        assert all(v>0 for v in x)
        assert not out or d>out[-1][0]
        u,c,e=x
        assert abs(stamp(x)-math.log((u/c)/(u/e)))<1e-14
        assert abs(stamp(x)-math.log((2*u/c)/(2*u/e)))<1e-14
        out.append((d,x))
    assert stamp((4.,2.,3.),(2.,2.,3.),"chf")<stamp((4.,2.,3.))
    print(json.dumps(dict(metrics=audit(out),pin=PIN),sort_keys=True,indent=2))
