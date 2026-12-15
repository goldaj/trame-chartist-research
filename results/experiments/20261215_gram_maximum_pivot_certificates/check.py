from itertools import product
from collections import Counter
import json

def pivot(r):
    j=max(range(len(r)),key=lambda i:abs(r[i]))
    return j if r[j] else None
def issue(r,threshold):
    return next((i for i,x in enumerate(r) if abs(x)>=threshold),None)
assert issue((2,0,3,-3),2)==0 and pivot((2,0,3,-3))==2
assert issue((2,0,3,-3),3)==2 and pivot((0,0,0)) is None
measure={k:Counter() for k in (2,3)}
den=Counter();hit=Counter();vol=Counter()
for r in product(range(-3,4),repeat=6):
    p=pivot(r)
    if p is None:continue
    for d in range(1,6):
        w=pivot(r[:d])
        if w is not None:
            den[d]+=1
            hit[d]+=int(w==p)
    for k in (2,3):
        j=issue(r,k);C=measure[k];C["paths"]+=1
        if j is not None and j<5:
            C["early"]+=1
            C["correct_early"]+=int(j==p)
            C["lead_steps"]+=5-j
            C["lead_correct_steps"]+=int(j==p)*(5-j)
            if k==3:vol[j+1]+=1
        else:C["wait"]+=1
assert measure[3]["early"]==measure[3]["correct_early"]
assert measure[2]["early"]>measure[3]["early"]
ref=sum(vol[d]*hit[d]/den[d] for d in vol)
print(json.dumps(dict(total=7**6,zero=1,arms=measure,witness=dict(matched_early=sum(vol.values()),
      expected_correct=ref,rate=ref/sum(vol.values()),by_depth=dict(vol))),indent=2))
