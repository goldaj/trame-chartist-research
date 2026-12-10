"""Audit whether daily discretization preserves weekly stablecoin words."""
from collections import Counter,defaultdict
from datetime import timedelta
from pathlib import Path
import json
import sys
from research.trame_parallel.world_stable_share import read,classify

def choose(c):
    return min(c,key=lambda z:(-c[z],z))

def audit(raw):
    a=raw["usdc"];b=raw["usdt_eth"]
    available=a.keys()&b.keys()
    obj={}
    for mode in ("total","share"):
        x={d:(a[d]+b[d] if mode=="total" else a[d]/(a[d]+b[d])) for d in available}
        train=defaultdict(Counter);prior=Counter();test=[]
        collisions=defaultdict(set)
        for t in sorted(x):
            dates=[t-timedelta(days=i) for i in range(7,-1,-1)]
            if not all(d in x for d in dates):continue
            v=[x[d] for d in dates]
            daily=[classify(b/a) for a,b in zip(v,v[1:])]
            h=(daily.count(-1),daily.count(0),daily.count(1))
            weekly=classify(v[-1]/v[0])
            if t.year<2021:
                train[h][weekly]+=1;prior[weekly]+=1
            else:
                test.append((h,daily[-1],weekly))
                collisions[h].add(weekly)
        default=choose(prior);scores=defaultdict(Counter);cls=Counter()
        for h,last,goal in test:
            cls[goal]+=1
            for key,guess in (("last",last),("majority",int(h[2]>h[0])-int(h[2]<h[0])),
                              ("counts",choose(train[h]) if h in train else default),
                              ("constant",default)):
                scores[key][goal]+=guess==goal
        obj[mode]=dict(n=len(test),support=cls,
            correct={k:dict(v) for k,v in scores.items()},ambiguous_histograms=sum(len(a)>1 for a in collisions.values()))
    print(json.dumps(obj,sort_keys=True,indent=2))

if __name__=="__main__":audit(read(Path(sys.argv[1]),"SplyCur"))
