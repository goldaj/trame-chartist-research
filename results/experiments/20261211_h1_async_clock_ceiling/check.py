from pathlib import Path
import runpy,sys,json
import numpy as np
from research.token_grammar import triscope as tr
_,parser,source=sys.argv
sys.argv=[parser,source]
base=runpy.run_path(parser)
encode,utc,days=[base[k] for k in ("encode","utc","days")]
events=np.array([utc(b) for a,b in zip(days,days[1:]) if encode(a,b,utc(b)) is not None])
assert len(events)==743
d,_=tr.hourly(Path("."),54)
t=d["t"];y=np.asarray(d["y"],dtype=bool)
c=d["cut"]>d["prior"]
assert len(t)==43800 and max(t)<1640995200
o=t-3600
j=np.searchsorted(events,o,side="right")-1
age=o-events[np.maximum(j,0)]
def ba(cc):return (np.mean(cc[y])+np.mean(~cc[~y]))/2
out={}
for n in (1,6):
    m=(j>=0)&(age<n*3600)
    out[n]=dict(n=int(m.sum()),repairs=int((m&(y!=c)).sum()),oracle=float(ba(np.where(m,y,c))))
print(json.dumps(dict(baseline=float(ba(c)),out=out)))
