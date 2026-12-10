"""First loss of phase ambiguity in an insertion/mismatch finite-state parser."""
from itertools import product
from collections import Counter
import json
MOTIF=(1,1,-1,-1)

def update(cost,x):
    return tuple(min(cost[j]+1,cost[(j-1)%4]+int(x!=MOTIF[(j-1)%4])) for j in range(4))

def dyn(xs):
    a=(0,)*4
    for x in xs:
        a=update(a,x)
    return a

def slow(xs):
    out=[2*len(xs)+1]*4
    for p0 in range(4):
        for choices in product((False,True),repeat=len(xs)):
            p=p0;k=0
            for x,advance in zip(xs,choices):
                if advance:k+=int(x!=MOTIF[p]);p=(p+1)%4
                else:k+=1
            out[p]=min(out[p],k)
    return tuple(out)

def token(xs):
    a=(0,)*4
    for j,x in enumerate(xs,1):
        before=a.count(min(a))
        a=update(a,x)
        v=min(a)
        if j>=4 and before>1 and a.count(v)==1:
            return dict(length=j,phase=a.index(v),earlier_alternatives=before,cost=v/j,margin=(sorted(a)[1]-v)/j)
    return None

def main():
    checked=0
    for j in range(9):
        for xs in product((-1,1),repeat=j):
            assert dyn(xs)==slow(xs)
            checked+=1
    counts=Counter();arms={};fixture=None;append_checks=0
    for xs in product((-1,1),repeat=12):
        r=token(xs)
        if r:
            counts[r["length"]]+=1
            assert token(xs[:r["length"]])==r
            for s in product((-1,1),repeat=2):
                assert token(xs+s)==r
                append_checks+=1
        key=(sum(x==1 for x in xs),sum(a!=b for a,b in zip(xs,xs[1:])),xs[-1])
        d=arms.setdefault(key,{})
        d.setdefault(r is not None,xs)
        if fixture is None and len(d)==2:
            encode=lambda z:''.join('+' if x==1 else '-' for x in z)
            fixture={"with_cut":encode(d[True]),"without_cut":encode(d[False]),"token":token(d[True]),"key":key}
    assert fixture and counts and sum(counts.values())<4096
    print(json.dumps({"dp_checks":checked,"append_checks":append_checks,"emissions_by_length":dict(sorted(counts.items())),
                      "fixture":fixture,"n":4096},indent=2,sort_keys=True))
if __name__=="__main__":main()
