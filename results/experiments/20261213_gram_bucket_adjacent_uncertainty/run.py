from itertools import product
from functools import lru_cache
import json
A=tuple(product((-1,0,1), repeat=2))
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def rev(w,i):return w[:i]+(w[i+1],w[i])+w[i+2:]
def sign(lo,hi):return 1 if lo>0 else -1 if hi<0 else 0
@lru_cache(None)
def atomic_exact(w):
    opts=[(((x,0),(0,y)),((0,y),(x,0))) if x*y else (((x,y),),) for x,y in w]
    ref=[]
    for blocks in product(*opts):
        v=sum(blocks,())
        ref.append(sum(det(p,q) for i,p in enumerate(v) for q in v[i+1:]))
    return min(ref),max(ref)
@lru_cache(None)
def state(w):
    g=sum(det(p,q) for i,p in enumerate(w) for q in w[i+1:])
    h=sum(abs(a*b) for a,b in w)
    ds=[0]+[-2*det(p,q) for p,q in zip(w,w[1:])]
    lo,hi=g-h+min(ds),g+h+max(ds)
    ref=[atomic_exact(w)]+[atomic_exact(rev(w,i)) for i in range(len(w)-1)]
    assert (lo,hi)==(min(l for l,r in ref),max(r for l,r in ref))
    assert (g-h,g+h)==ref[0]
    valid=len(w)>=3 and all(abs(sum(x[k] for x in w))<=1 for k in (0,1))
    return (sign(g-h,g+h),sign(lo,hi)) if valid else (0,0)
@lru_cache(None)
def first(w):
    if not w:return ((0,0),(0,0))
    return tuple((len(w),s) if not old[0] and s else old for old,s in zip(first(w[:-1]),state(w)))

def main():
    c=dict(neither=0,same=0,delayed=0,removed=0,retained_sign_changes=0)
    witnesses={}; ex=None
    for w in product(A,repeat=5):
        old,new=first(w); n,s=old; m,v=new
        assert not m or 0<n<=m
        for i in range(1,6):assert first(w[:i])==tuple(x if x[0]<=i else (0,0) for x in (old,new))
        assert first(tuple((b,a) for a,b in w))[1]==(m,-v)
        k="neither" if not n else "removed" if not m else "same" if n==m else "delayed"
        c[k]+=1
        c["retained_sign_changes"]+=bool(m and s!=v)
        if n and ex is None:
            prefix=w[:n]; kept=n==m; key=(tuple(sorted(prefix)),s)
            other=witnesses.setdefault(key,{})
            if not kept in other:other[kept]=prefix
            if len(other)==2:ex={"retained":other[True],"not_retained":other[False],"old_sign":s}
    assert c["same"]+c["delayed"]+c["removed"]==11408
    assert state.cache_info().currsize==66429
    print(json.dumps(dict(words=59049,checked_prefixes=66429,counts=c,example=ex),indent=2))
if __name__=="__main__":main()
