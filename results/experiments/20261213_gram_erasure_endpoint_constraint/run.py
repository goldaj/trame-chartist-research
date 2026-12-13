from functools import lru_cache
from itertools import product
import json
A=(-1,0,1); PAIRS=tuple(product(A,repeat=2))
def hits(w):
    value=0
    for i,x in enumerate(w,1):
        value+=x
        if abs(value)==3:return (1 if value>0 else -1,i)
    return (0,0)
def direct(w,total):
    ps=[h for h in PAIRS if total is None or sum(h)==total]
    return {hits(w[:2]+p+w[4:]) for p in ps}
def dp(w,total):
    # Store only live (partial-sum, gap-sum) and absorbed (sign,first-time,gap-sum).
    states={(0,0,0,0)} # alive level, sign, first-time, gap-sum
    for i,x in enumerate(w,1):
        hole=i in (3,4)
        nxt=set()
        for level,s,first,bridge in states:
            for v in A if hole else (x,):
                h=bridge+(v if hole else 0)
                if i==4 and total is not None and h!=total:continue
                if s:nxt.add((0,s,first,h));continue
                p=level+v
                nxt.add((0,1 if p>0 else -1,i,h) if abs(p)==3 else (p,0,0,h))
        states=nxt
    return {(s,i) for _,s,i,_ in states}
@lru_cache(None)
def cert(w,total):
    if len(w)<4:return None
    d=direct(w,total);assert d==dp(w,total)
    signs={s for s,i in d}
    if len(signs)!=1 or 0 in signs:return None
    s=next(iter(signs))
    dates=[i for _,i in d]; return(s,min(dates),max(dates))
def first(w,total):
    for n in range(4,len(w)+1):
        c=cert(w[:n],total)
        if c:return (n,*c)
    return None

def main():
    stats=dict(n=0,bridge=0,unbounded=0,bridge_only=0,earlier=0,exact=0,exact_only=0,zero=0,
               zero_unproved_at_own_time=0,zero_wrong_possible=0,prefix_checks=0)
    example=None
    for core in product(A,repeat=7):
        w=core[:2]+(None,None)+core[2:]
        un=first(w,None);z=hits(core[:2]+(0,0)+core[2:])
        for h in range(-2,3):
            f=first(w,h);stats["n"]+=1
            if un:stats["unbounded"]+=1
            if f:
                n,s,a,b=f
                assert n>=max(4,b)
                stats["bridge"]+=1;stats["exact"]+=a==b
                stats["bridge_only"]+=not un;stats["earlier"]+=bool(un and n<un[0])
                stats["exact_only"]+=(a==b and (not un or un[2]!=un[3]))
                if not un and a!=b and example is None:example=dict(observed=w,total=h,certificate=f)
                if un:assert un[0]>=n and un[1]==s and un[2]<=a<=b<=un[3]
            if z[0]:
                stats["zero"]+=1
                observed=cert(w[:max(4,z[1])],h)
                stats["zero_unproved_at_own_time"]+=not (observed and observed==(z[0],z[1],z[1]))
                stats["zero_wrong_possible"]+=(-z[0] in {v for v,_ in direct(w,h)})
            for n in range(4,10):
                assert first(w[:n],h)==(f if f and f[0]<=n else None);stats["prefix_checks"]+=1
    print(json.dumps(dict(**stats,compared_distinct_prefix_constraints=cert.cache_info().currsize,example=example),indent=2))
if __name__=="__main__":main()
