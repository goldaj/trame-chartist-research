"""Divergence of lexicographical segmentation clocks on sign and magnitude."""
from functools import lru_cache
import itertools,json

@lru_cache(None)
def first(w):
    n=len(w); j=1;k=0
    while j<n and w[k]<=w[j]:
        k=0 if w[k]<w[j] else k+1
        j+=1
    return j-k

def proj(w):
    return tuple(x>=2 for x in w),tuple(x in (0,3) for x in w)
def event(w,compl=False,loss=False):
    a,b=proj(w)
    if compl:b=tuple(not x for x in b)
    seen=0
    for n in range(4,len(w)+1):
        p,q=first(a[:n]),first(b[:n])
        if max(p,q)>=n:
            if loss and seen and min(p,q)<n:return n,p,q,seen
            seen=0
            continue
        if p==q:seen=p
        elif seen:return n,p,q,seen
    return 0,0,0,0
def run():
    base=[0]*9; control=[0]*9; m={}; ex=None; by={}; lost=[0]*9; exloss=None
    for w in itertools.product(range(4),repeat=8):
        n,p,q,s=event(w);base[n]+=1;control[event(w,True)[0]]+=1
        lf=event(w,loss=True);lost[lf[0]]+=1
        if lf[0] and exloss is None:exloss=dict(w=w,event=lf)
        signature=tuple(sorted(w))
        if n>0:
            m[f'{p}>{q}' if p>q else f'{p}<{q}']=m.get(f'{p}>{q}' if p>q else f'{p}<{q}',0)+1
            if ex is None and signature in by:
                ex=dict(closure=w,no_closure=by[signature],trace=[(z,*(first(p[:z]) for p in proj(w))) for z in range(4,n+1)],event=(n,p,q,s))
        else:by[signature]=w
    print(json.dumps(dict(main=base,complement_magnitude=control,example=ex,displacements=m,one_clock_loses_proper=lost,loss_example=exloss),sort_keys=True,indent=2))
if __name__=="__main__":run()
