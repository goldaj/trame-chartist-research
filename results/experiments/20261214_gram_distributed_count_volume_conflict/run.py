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
def main():
    c=Counter();fixture=None
    for w in product((-7,-3,-1,1,3,7),repeat=6):
        c["words"]+=1
        for i in range(4,7):
            u=w[:i]
            ref=conflict(u)
            expected=ref if ref and all(conflict(u[:j]+u[j+1:])==ref for j in range(i)) else 0
            assert robust(u)==expected
        a,b,d=[first(w,fn) for fn in (conflict,robust,dropbig)]
        c["raw_emission"]+=bool(a[0])
        c["certified_emission"]+=bool(b[0])
        c["largest_removed_emission"]+=bool(d[0])
        c["largest_only_or_early"]+=bool(d[0]) and (not b[0] or d[0]<b[0])
        if d[0] and not robust(w[:d[0]]) and fixture is None:fixture=w[:d[0]]
        if b[0]:
            assert first(w[:b[0]],robust)==b and first(tuple(-x for x in w),robust)==(b[0],-b[1])
            assert first(w[:b[0]-1],robust)==(0,0)
    print(json.dumps(dict(metrics=c,example=fixture),indent=2))
if __name__=="__main__":main()
