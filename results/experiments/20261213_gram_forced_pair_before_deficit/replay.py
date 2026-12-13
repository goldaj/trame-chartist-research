from itertools import product
from functools import lru_cache
from collections import Counter
import json
def calc(a,b):
    t=len(a)-1
    A=[(i,x) for i,x in enumerate(a) if x];B=[(i,x) for i,x in enumerate(b) if x]
    MA={i for i,(u,x) in enumerate(A) if u+x<=t};MB={j for j,(v,y) in enumerate(B) if v+y<=t}
    E=[{j for j,(v,y) in enumerate(B) if abs(u-v)<=min(x,y)} for u,x in A]
    return A,B,MA,MB,E
def matches(E,MA,MB,ban=None,early=False):
    found=[]
    def f(i,U,M):
        if i==len(E):
            if MB<=U:
                found.append(M);return early
            return False
        if i not in MA and f(i+1,U,M):return True
        for j in E[i]-U:
            if (i,j)!=ban and f(i+1,U|{j},M|{(i,j)}):return True
        return False
    f(0,set(),set());return found
@lru_cache(maxsize=None)
def at(a,b):
    A,B,MA,MB,E=calc(a,b);ms=matches(E,MA,MB)
    if not ms:return None
    F=set.intersection(*ms);fo={(i,j) for i in MA for j in MB&E[i] if not matches(E,MA,MB,ban=(i,j),early=True)}
    assert fo=={(i,j) for i,j in F if i in MA and j in MB}
    wit={(i,j) for i in MA for j in MB&E[i] if len(E[i])==1 or sum(j in e for e in E)==1}
    def convert(x):return {(A[i][0],B[j][0]) for i,j in x}
    return convert(fo),convert(wit)
words=list(product((0,1,2),repeat=4));out=Counter();ex=None
for a,b in product(words,repeat=2):
    last=set();f0=f1=None;e0=e1=False
    for t in range(4):
        r=at(a[:t+1],b[:t+1])
        if r is None:break
        x,y=r
        assert last<=x and y<=x;last=x
        if x and f0 is None:f0=(t,x)
        if y and f1 is None:f1=(t,y)
        if x-y:
            e0=True
            if ex is None:
                ex=dict(prefix_a=a[:t+1],prefix_b=b[:t+1],time=t,forced=sorted(x),degree_one=sorted(y))
    out["pair_found"]+=f0 is not None
    out["witness_found"]+=f1 is not None
    out["different_first"]+=f0!=f1
    out["has_nonlocal_pair"]+=e0
    out["pair_only"]+=f0 is not None and f1 is None
print(json.dumps(dict(words=3**8,counts=out,unique_prefixes=at.cache_info().currsize,fixture=ex),indent=2))
