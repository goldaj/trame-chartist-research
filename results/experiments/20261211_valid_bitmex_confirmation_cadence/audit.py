import sys,runpy,json,numpy as np
from pathlib import Path
prog=sys.argv[1]
files=sys.argv[2:]
sys.argv=[prog]
z=runpy.run_path(prog)
M=z["M"]
rng=np.random.default_rng(20261211)
for p in files:
    d=z["signals"](*z["read"](p))
    O=range(min(d),max(d)+M,M)
    source={o:(d[o][0],d[o][1]) if o in d and o-M in d else (None,None) for o in O}
    a=z["parse"](source)
    active=[o for o,(x,y) in source.items() if x is not None]
    # Shuffle confirmation polarity at nonzero events, preserving event times and sign counts day by day.
    known=[o for o in active if source[o][1]!=0]
    signs=[source[o][1] for o in known]
    expected=[]
    c=dict(source)
    for k in range(250):
        for o,y in zip(known,rng.permutation(signs)): c[o]=(c[o][0],int(y))
        expected.append(len(z["parse"](c)))
    print(json.dumps({"day":Path(p).name[:10],"active":len(active),
       "prime_changes":sum(source[o][0]!=0 for o in active),"oi_changes":len(known),"fresh":len(a),"shuffled_median":float(np.median(expected)),"shuffled_95":np.quantile(expected,[.025,.975]).tolist()}))
