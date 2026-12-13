from itertools import product
from fractions import Fraction as F
import json
# Two historical calibration folds; the four distances in each are
# increasing on the same side of each fold's reference threshold.
x=list(map(F,[1,2,3,4]))
base=[(f,k) for k in range(4) for f in (0,1)]
top=lambda d:set(sorted(base,key=lambda fk:(d[fk],fk))[-4:])
raw=top({(f,k):x[k] for f,k in base})
rank=top({(f,k):k for f,k in base})
assert raw==rank
n=lost=0; swaps={}
for a,b in product([F(1,4),F(1,2),F(1),F(2),F(4)],repeat=2):
    dist={(f,k):(a,b)[f]*x[k] for f,k in base}
    picked=top(dist)
    ranked=top({(f,k):sorted(dist[f,j] for j in range(4)).index(dist[f,k]) for f,k in base})
    assert ranked==rank and all(v>0 for v in dist.values())
    n+=1;lost+=picked!=raw
    d=len(raw-picked)
    swaps[d]=swaps.get(d,0)+1
print(json.dumps(dict(cases=n,raw_changed=lost,raw_replacements=swaps,rank_changed=0)))
