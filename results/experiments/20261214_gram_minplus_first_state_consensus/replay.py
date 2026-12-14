from itertools import product
from functools import reduce
from operator import or_
from collections import Counter
import json
A=(-1,0,1)
def emit(a,x):return abs(a-x) if a else 0
def one(b):return b!=0 and (b&(b-1))==0

def updates(w):
    cost=[emit(w[0],x) for x in A];start=[1,2,4]
    yield tuple(cost),tuple(start)
    for a in w[1:]:
        c=[];s=[]
        for x in A:
            q=[v+2*abs(p-x)+emit(a,x) for p,v in zip(A,cost)]
            z=min(q);c.append(z);s.append(reduce(or_,(start[i] for i,v in enumerate(q) if v==z),0))
        cost,start=c,s
        yield tuple(c),tuple(s)

def exhaustive(w):
    rows=[[] for _ in A]
    for x in product(A,repeat=len(w)):
        g=sum(emit(a,b) for a,b in zip(w,x))+2*sum(abs(a-b) for a,b in zip(x,x[1:]))
        rows[x[-1]+1].append((g,1<<(x[0]+1)))
    cost=tuple(min(c for c,b in r) for r in rows)
    return cost,tuple(reduce(or_,(b for c,b in r if c==v),0) for r,v in zip(rows,cost))

def main():
    n=Counter(); G={}; ex=None;dur=Counter();rev=None
    for length in range(1,6):
        for w in product(A,repeat=length):
            assert list(updates(w))[-1]==exhaustive(w);n["tested_prefixes_by_paths"]+=1
    for w in product(A,repeat=8):
        p=(0,0);q=(0,0);changed=False; sign=next(((i,x) for i,x in enumerate(w,1) if x),(0,0))
        for i,(c,b) in enumerate(updates(w),1):
            weak=reduce(or_,(v for j,v in enumerate(b) if c[j]==min(c)),0)
            strong=reduce(or_,b,0)
            if p[0]:assert strong==p[1]
            if q[0] and weak!=q[1]:
                changed=True
                if rev is None or i<len(rev[0]):rev=(w[:i],q,weak)
            if one(strong) and not p[0]:p=i,strong
            if one(weak) and not q[0]:q=i,weak
        n["words"]+=1;n["strong"]+=bool(p[0]);n["global"]+=bool(q[0]);n["global_nonpersistent"]+=changed
        n["diff_strong_initial_vs_first_nonzero"]+=bool(p[0] and p[1]!=(1<<(sign[1]+1)))
        if p[0]:dur[p[0]]+=1
        g=(tuple(w.count(v) for v in A),sign,w[-1],q)
        G.setdefault(g,{}).setdefault(p,w)
    for g,v in G.items():
        n["matched_collision_groups"]+=len(v)>1
        if any(c[0] for c in v) and any(not c[0] for c in v) and ex is None:ex=[g,list(v.items())[:5]]
    print(json.dumps(dict(metrics=n,durations=dur,collision=ex,global_revision=rev),indent=2))
if __name__=="__main__":main()
