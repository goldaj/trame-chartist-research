from itertools import product
from collections import Counter
import json

def words(p,entry,w):
    A=0;pending=False;out=[]
    for i,x in enumerate(p):
        old=A
        if entry==i:A=1
        if pending and abs(x-A)<=w:
            cat="no_update"
            if old!=A:
                assert i>0
                only_price=abs(x-old)<=w
                only_anchor=abs(p[i-1]-A)<=w
                cat={(True,False):"price_suffices_only",(False,True):"anchor_suffices_only",
                     (True,True):"either_suffices",(False,False):"joint_required"}[only_price,only_anchor]
                if x==p[i-1]:assert cat=="anchor_suffices_only"
            out.append((i,cat))
            pending=False
        elif not pending and abs(x-A)>=2:pending=True
    return tuple(out)
assert words((-2,1),1,0)==((1,"joint_required"),)
assert words((-2,2,2),2,1)==((2,"anchor_suffices_only"),)
assert words((-2,-2,0),2,1)==((2,"price_suffices_only"),)
assert words((-2,2,0),2,1)==((2,"either_suffices"),)
results={}
for band in (0,1):
    S=Counter()
    for path in product(range(-2,3),repeat=5):
        for a in range(6):
            R=words(path,a,band);S["cases"]+=1
            for i,c in R:
                S[c]+=1
                if i==a:
                    S["updated_return"]+=1
                    S["flat_on_update"]+=int(path[i]==path[i-1])
            for n in range(1,6):
                assert words(path[:n],a,band)==tuple(e for e in R if e[0]<n)
                S["prefix_assertions"]+=1
    assert (S["price_suffices_only"]+S["anchor_suffices_only"]+S["either_suffices"]+S["joint_required"])==S["updated_return"]
    if band==0:assert S["price_suffices_only"]+S["either_suffices"]==0
    results[str(band)]=dict(S)
print(json.dumps(results,indent=2))
