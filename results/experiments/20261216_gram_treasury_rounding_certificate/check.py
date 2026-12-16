from itertools import product
from pathlib import Path
from collections import Counter
import json,numpy as np
from research.s3r_d1.treasury import source
PINS={2020:"59444366e710574c87cce249192d24dcb688915df77533757d0786e6f3cc9736",2021:"879fb2f5bb2f0cee08971ba17fd2e98f304342c64622ce2ecad267a40ad430ef"}
# x is change of long rate, y is change of short rate, integer bps.
def certificate(x,y):
    if x-1>0 and x-y-2>0:return "yes"
    if x+1<=0 or x-y+2<=0:return "no"
    return "ambiguous"
for x,y in product(range(-10,11),repeat=2):
    possible={(x+ex>0 and x-y+ex-ey>0) for ex,ey in product((-1,1),repeat=2)}
    assert certificate(x,y)==({True}==possible and "yes" or {False}==possible and "no" or "ambiguous")
out={}
for year,checksum in PINS.items():
    meta,rows=source(Path("treasury_sources"),year)
    assert meta["sha256"]==checksum
    xs=[r for d,r in sorted(rows.items()) if d<int(np.datetime64("2021-12-06","s").astype("int64"))]
    ray=np.array(xs)[:,(0,2)]*100
    assert np.isfinite(ray).all() and np.allclose(ray,np.round(ray))
    dd=np.diff(np.round(ray).astype(int),axis=0)
    z=Counter()
    for y,x in dd:
        a=certificate(int(x),int(y))
        z[a]+=1
        z["sample"]+=1
        z["nominal_positive"]+=int(x>0 and x-y>0)
        z["nominal_positive_uncertain"]+=int(x>0 and x-y>0 and a!="yes")
        z["nonpositive_uncertain"]+=int(not(x>0 and x-y>0) and a=="ambiguous")
    out[year]=dict(z)
print(json.dumps(out,indent=2))
