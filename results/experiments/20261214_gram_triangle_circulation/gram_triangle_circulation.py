from itertools import product,permutations
from collections import Counter
import json
from gram_numeraire_signed_area import area,sub,first
def circ(a,b,c):return area(sub(a,c),sub(b,c))
def run():
    pool=tuple(product((-1,0,1),repeat=3));P=list(permutations(range(3)))
    D=((-1,0,1),(1,-1,1),(0,1,-1));C=Counter();E={}
    order=lambda i:(-1)**sum(i[j]>i[k] for j in range(3) for k in range(j+1,3))
    for p in product(pool,repeat=3):
        q=circ(*p);C['paths']+=1;C['emits']+=first(q) is not None
        for pi in P:
            r=circ(*(p[i] for i in pi));s=order(pi)
            assert all(x==s*y for x,y in zip(q,r))
            for t in range(4):
                a=first(q[:t+1]);b=first(r[:t+1])
                assert b==(None if a is None else (a[0],s*a[1]))
                C['permuted_prefixes']+=1
        for d in D:
            shifted=circ(*(sub(a,d) for a in p))
            assert shifted==q
            C['shifted_prefixes']+=4
        new=circ(p[0],p[1],D[0])
        if first(q)!=first(new):C['different_fourth_anchor']+=1
        if first(q) and first(new) and first(q)[1]!=first(new)[1]:
            E.setdefault('fourth_not_same_coordinates',dict(original=p,replacement=D[0],area=q,other=new))
    assert E
    return dict(counts=C,examples=E)
if __name__=='__main__':print(json.dumps(run(),indent=2))
