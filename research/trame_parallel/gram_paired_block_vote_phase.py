"""Two phase-shifted block votes over exactly the same observations."""
from functools import lru_cache
import itertools,json
from collections import Counter
STEP=(-2,-1,1,2)
def sign(x):return (x>0)-(x<0)
@lru_cache(None)
def votes(w,weight=True):
    a=sum(sign(w[i]+w[i+1]) for i in range(0,len(w),2))
    b=sum(sign(w[i]+w[i+1]) for i in range(1,len(w)-1,2))
    return (2*a,2*b+sign(w[0])+sign(w[-1])) if weight else (a,b+sign(w[0])+sign(w[-1]))
def event(w,kind="main"):
    old=False
    for n in range(4,len(w)+1,2):
        a,b=votes(w[:n],kind!="unweighted")
        selected=(a*b<0) if kind!="one_zero" else (a==0)!=(b==0)
        if n>=6 and selected and (kind=="instant" or old):return n,a,b
        old=a*b>0
    return 0,0,0
def run():
    h={k:Counter() for k in ("main","unweighted","instant","one_zero")};neg={};ex=None
    for w in itertools.product(STEP,repeat=8):
        for kind,g in h.items():g[event(w,kind)[0]]+=1
        n,a,b=event(w);key=tuple(sorted(w))
        if n and key in neg and ex is None:ex=dict(w=w,contrast=neg[key],prefix_before=votes(w[:n-2]),prefix_after=(a,b),length=n)
        if not n:neg[key]=w
    print(json.dumps(dict(counts=h,example=ex),sort_keys=True,indent=2))
if __name__=="__main__":run()
