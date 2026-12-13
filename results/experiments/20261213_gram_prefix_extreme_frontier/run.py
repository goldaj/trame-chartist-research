from itertools import product
from collections import defaultdict
def encode(w):
    s=lo=hi=0; r=[]
    for i,x in enumerate(w,1):
        s+=x
        if s<lo or s>hi:
            r.append((i,s));lo=min(lo,s);hi=max(hi,s)
    return len(w),s,tuple(r),lo,hi
def merge(a,b):
    n,s,r,lo,hi=a; m,t,z,*_=b
    p=list(r)
    for i,x in z:
        x+=s
        if x<lo or x>hi:
            p.append((n+i,x));lo=min(lo,x);hi=max(hi,x)
    return n+m,s+t,tuple(p),lo,hi
groups=defaultdict(set);nrec=maxrec=0
for w in product((-1,0,1),repeat=8):
    n,s,r,lo,hi=encode(w)
    nrec+=len(r);maxrec=max(maxrec,len(r))
    for k in range(9):assert merge(encode(w[:k]),encode(w[k:]))==encode(w)
    path=[];x=0
    for i,z in enumerate(w,1):x+=z;path.append((i,x))
    for a,b in product(range(1,5),repeat=2):
        hit=lambda L:next(((i,1 if x>0 else -1) for i,x in L if x<=-a or x>=b),(0,0))
        got=hit(r);assert got==hit(path)
        groups[lo,hi,s,a,b].add(got[1])
print(dict(mean=nrec/6561,max=maxrec,groups=len(groups),mixed=sum(len(v)>1 for v in groups.values())))
