from itertools import product,combinations
from collections import Counter
import json
words=list(product((-1,0,1),repeat=8))
def signature(w, mask, anchors):
    return tuple(w[i]+w[i+1] for i in range(7) if i not in mask)+tuple(w[i] for i in anchors)
def inspect(mask):
    adaptive=(0,mask[0]+1) if mask else (0,)
    complete=(0,)+tuple(i+1 for i in mask)
    choices={'bare':(),'first':(0,),'left_two':(0,1),'ends':(0,7),'adaptive_two':adaptive,'all_components':complete}
    out={}
    for name,s in choices.items():
        C=Counter(signature(w,mask,s) for w in words)
        out[name]=(sum(v==1 for v in C.values()),max(C.values()))
    assert out['all_components']==(len(words),1)
    return out
r={}
for k in range(3):
    K=list(combinations(range(7),k))
    R=[inspect(m) for m in K]
    r[k]=dict(masks=len(K),words_per_mask=len(words),
              arms={i:dict(unique=sum(x[i][0] for x in R),max_collision=max(x[i][1] for x in R)) for i in R[0]})
a=(0,)*8;b=(0,0,0,1,-1,1,-1,1)
assert a!=b and signature(a,(2,),(0,1))==signature(b,(2,),(0,1))
assert signature(a,(2,),(0,3))!=signature(b,(2,),(0,3))
print(json.dumps(r,indent=2))
