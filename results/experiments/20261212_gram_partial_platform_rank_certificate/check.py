from itertools import product,combinations
from collections import Counter
import json
V=((0,0),(1,0),(0,1),(1,1))
U=V+(None,)
def rank(vs):
    v=[x for x in vs if x not in (None,(0,0))]
    if not v:return 0
    return 2 if any(a*d!=b*c for (a,b),(c,d) in combinations(v,2)) else 1
def maxrank(v):
    return min(2,rank(v)+v.count(None))
def cert(a,b):
    if min(rank(a),rank(b))==2:return 'certified'
    if min(maxrank(a),maxrank(b))<2:return 'no'
    return 'unknown'
def completions(v):
    return product(*(V if x is None else (x,) for x in v))
def check():
    a=(None,V[1],V[2]);b=(V[2],V[3],None)
    assert cert(a,b)=='certified' and cert(a,(None,)*3)=='unknown'
    assert cert(a,(V[1],)*3)=='no'
    records=Counter()
    for a in product(U,repeat=3):
        ra={rank(z)==2 for z in completions(a)}
        for b in product(U,repeat=3):
            rb={rank(z)==2 for z in completions(b)}
            together={x and y for x,y in product(ra,rb)}
            projected={True} if cert(a,b)=='certified' else {False} if cert(a,b)=='no' else {False,True}
            assert together==projected
            for i in range(1,3):
                if cert(a[:i],b[:i])=='certified':assert together=={True}
            label=cert(a,b);records[label]+=1
            if label=='certified' and (None in a or None in b):records['certified_with_gaps']+=1
            if rank(a+b)==2 and label!='certified':records['pooled_false_certification']+=1
            if (a==(None,)*3 or b==(None,)*3):
                records['platform_absent']+=1
                assert label!='certified'
    print(json.dumps(records,sort_keys=True))
if __name__=="__main__":check()
