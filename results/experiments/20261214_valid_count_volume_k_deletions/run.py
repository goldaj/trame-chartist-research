from itertools import product
from collections import Counter
import json

def sg(v):return (v>0)-(v<0)
def axes(w):
    return sum(sg(x) for x in w),sum(w)
def conflict(w):
    c,q=axes(w)
    return sg(q) if c*q<0 else 0
def robust(w):
    c,q=axes(w);k=conflict(w)
    if not k:return 0
    return k if (abs(c)>1 and ((q>max(w)) if q>0 else (q<min(w)))) else 0
def dropbig(w):
    j=max(range(len(w)),key=lambda i:abs(w[i]))
    s=conflict(w)
    return s if s and conflict(w[:j]+w[j+1:])==s else 0
def first(w,fn):
    return next(((i,s) for i in range(4,len(w)+1) if (s:=fn(w[:i]))), (0,0))
from itertools import combinations
def cert(w,k):
    c,q=axes(w);sgq=conflict(w)
    if not sgq:return 0
    sc=sg(c)
    major=sum(sg(x)==sc for x in w)
    extremes=sorted((abs(x) for x in w if sg(x)==sgq),reverse=True)
    return sgq if abs(c)>min(k,major) and abs(q)>sum(extremes[:k]) else 0
def worst(w,k):
    r=conflict(w)
    if not r:return 0
    for i in range(1,k+1):
        for banned in combinations(range(len(w)),i):
            if conflict(tuple(x for j,x in enumerate(w) if j not in banned))!=r:return 0
    return r
def main():
    c=Counter();fixture=None
    for w in product((-7,-3,-1,1,3,7),repeat=6):
        c["words"]+=1
        for n in range(4,7):
            u=w[:n];c["prefixes"]+=1
            prev=bool(conflict(u))
            for k in (1,2,3):
                y=cert(u,k)
                assert y==worst(u,k)
                assert not y or prev
                prev=bool(y);c[f"known_k{k}"]+=bool(y)
    # A true witness for k=2 even when no such result occurs in the small grid.
    w=(-7,-7,-7,-7,1,1,1,1,1,1,1)
    assert cert(w,2)==worst(w,2)==-1 and cert(w,3)==worst(w,3)==0
    print(json.dumps(dict(metrics=c,example_k2=w),indent=2))
if __name__=="__main__":main()
