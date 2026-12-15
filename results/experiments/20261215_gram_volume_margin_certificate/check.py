from itertools import product,accumulate
from collections import Counter
import json
def q(x):return tuple(j//4 for j in accumulate(x))
def limits(x):return tuple(((s-int(s>0))//4,(s+1)//4) for s in accumulate(x))
def mutation(x,i,j,h):
    y=list(x);y[i]+=h;y[j]-=h;return y
out=Counter()
for x in product((0,1,3,7),repeat=6):
    a=q(x);V=[];any_move=False
    for i,w in enumerate(x):
        for d in (-1,1):
            if w+d<0:continue
            y=list(x);y[i]+=d;V.append(q(y))
        if w>0:
            for j in range(len(x)):
                if j==i:continue
                h=q(mutation(x,j,i,1))
                assert h[-1]==a[-1]
                changed=h!=a
                any_move |= changed
                out['transfers']+=1
                out['transfer_changes']+=changed
    L=list(zip(*([a]+V)))
    c=limits(x);assert tuple((min(w),max(w)) for w in L)==c
    d=[lo==hi for lo,hi in c]
    out['certified_prefixes']+=sum(d)
    out['all_dates_robust']+=all(d)
    out['final_robust']+=d[-1]
    out['final_only_false_security']+=d[-1] and not all(d)
    out['any_transfer_changes']+=any_move
    for i in range(len(x)):
        assert limits(x[:i])==c[:i]
assert q([3,1])==(0,1) and q([4,0])==(1,1)
print(json.dumps(dict(words=4**6,dates=6,results=dict(out)),indent=2))
