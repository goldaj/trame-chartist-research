from itertools import product
from pathlib import Path
from collections import Counter
import json,numpy as np
from research.s3r_d1.treasury import source
PINS={2019:"526ee267e36f080d5519445b711a09683dcd01df2f71775424280d126cff0561",2020:"59444366e710574c87cce249192d24dcb688915df77533757d0786e6f3cc9736",2021:"879fb2f5bb2f0cee08971ba17fd2e98f304342c64622ce2ecad267a40ad430ef"}
def cert(x,y):
    lo=(len(y)-1)*(sum(x)-max(x))-(len(x)-1)*(sum(y)-min(y))
    hi=(len(y)-1)*(sum(x)-min(x))-(len(x)-1)*(sum(y)-max(y))
    return lo,hi
cnt=0
for row in product((0,1,4),repeat=7):
    x,y=row[:3],row[3:]
    v=[(len(y)-1)*(sum(x)-a)-(len(x)-1)*(sum(y)-b) for a,b in product(x,y)]
    assert cert(x,y)==(min(v),max(v));cnt+=len(v)
rows={}
for year,checksum in PINS.items():
    meta,part=source(Path("treasury_sources"),year)
    assert meta["sha256"]==checksum
    rows.update(part)
days=sorted(rows)
levels=np.array([rows[d][2] for d in days])*100
assert np.isfinite(levels).all() and np.allclose(levels,np.round(levels))
powers=np.diff(np.rint(levels).astype(int))**2
out={}
for year in ("2020","2021"):
    z=Counter()
    for i,d in enumerate(days):
        if i<25 or not str(np.datetime64(d,"s")).startswith(year) or d>=int(np.datetime64("2021-12-06","s").astype("int64")):continue
        x,y=powers[i-5:i],powers[i-25:i-5]
        hi0=4*sum(x)>sum(y)
        lo,hi=cert(x,y)
        z["n"]+=1
        z["positive"]+=int(hi0)
        z["positive_certified"]+=int(hi0 and lo>0)
        z["positive_uncertain"]+=int(hi0 and lo<=0 and hi>0)
        z["positive_all_reverse"]+=int(hi0 and hi<=0)
        z["uncertain"]+=int(lo<=0 and hi>0)
        z["negative_certified"]+=int(hi<=0)
    out[year]=dict(z)
print(json.dumps(dict(synthetic_pairs=cnt,years=out),indent=2))
