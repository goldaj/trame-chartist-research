from itertools import product,accumulate
from pathlib import Path
import runpy
import sys
import json
from collections import Counter
if len(sys.argv)!=3:raise SystemExit("check.py <gram/check.py> <gbtc-bounded.json>")
parser,source=sys.argv[1:]
sys.argv=[parser,source]
base=runpy.run_path(parser)
parse,reverse,encode,utc,days=[base[k] for k in ("parse","reverse","encode","utc","days")]
unique=tied_bad=0
for n in range(1,8):
    for rr in product((-1,0,1),repeat=n):
        p=list(accumulate(rr))
        z=[0]+p
        d=parse(p)[1]!=parse(reverse(p))[1]
        if z.count(min(z))==z.count(max(z))==1:
            assert not d
            unique+=1
        else:tied_bad+=d
assert tied_bad>0
result={}
for a,b in zip(days,days[1:]):
    p=encode(a,b,utc(b))
    if p is None:continue
    shift=[p[-1]-p[-2]] if len(p)>1 else list(p)
    shift.extend(x+shift[0] for x in p[:-1])
    s,w,e=parse(p);s1,w1,e1=parse(shift)
    assert e==e1
    k=str(min(4,(b-a).days))
    c=result.setdefault(k,Counter())
    c["n"]+=1;c["order_missing"]+=w==0
    c["order_changed"]+=w!=w1;c["excursion_changed"]+=s!=s1
assert sum(v["n"] for v in result.values())==743
print(json.dumps(dict(unique=unique,tied_counterexamples=tied_bad,rows=result),sort_keys=True))
