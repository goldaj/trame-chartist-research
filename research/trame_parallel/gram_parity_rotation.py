"""When terminal dual parity and first boundary disagree under rotation."""
from collections import Counter
from itertools import product
import json
from research.trame_parallel.gram_parity_order import scan

def audit():
    c=Counter();examples={}
    for w in product(range(4),repeat=7):
        a,b=scan(w)
        if b[:2]!=(0,0):continue
        c["even_margins"]+=1
        z=[]
        for i in range(len(w)):
            x=w[i:]+w[:i]
            aa,bb=scan(x)
            assert bb==b
            z.append(aa[0])
        if len(set(z))>1:
            c["first_boundary_noninvariant"]+=1
            if min(z)==0:c["includes_open_rotation"]+=1
            else:c["all_closed_but_inconsistent_time"]+=1
            examples.setdefault("distinct",dict(word=w,closures=z,state=b))
    assert c["includes_open_rotation"]>0
    return dict(words=4**7,counts=c,examples=examples)
if __name__=="__main__":
    print(json.dumps(audit(),sort_keys=True,indent=2))
