"""Two marginal alternating subsequences extend while their joint maximum stalls."""
import itertools,json
from functools import lru_cache
from collections import Counter

def alt(w):
    return int(bool(w))+sum(a!=b for a,b in zip(w,w[1:]))
@lru_cache(None)
def clocks(w):
    a=tuple(x>=2 for x in w);b=tuple(x in (0,3) for x in w)
    p,q=tuple(x for x in w if x%2==0),tuple(x for x in w if x%2==1)
    return alt(a),alt(b),max(alt(p),alt(q)),alt(p),alt(q)
def event(w,kind="main"):
    last=clocks(w[:3])
    for n in range(4,len(w)+1):
        a,b,j,p,q=clocks(w[:n])
        grow=(a>last[0],b>last[1]);flat=j==last[2]
        ok=all(grow) and flat
        if kind=="any":ok=any(grow) and flat
        if kind=="joint":ok=j>last[2]
        if kind=="both":ok=all(grow)
        if ok:return n,a,b,j,1+(p>q)-(p<q)
        last=(a,b,j,p,q)
    return 0,0,0,0,0
def run():
    h={k:Counter() for k in ("main","any","joint","both")};e=None;neg={}
    for w in itertools.product(range(4),repeat=8):
        for k in h:h[k][event(w,k)[0]]+=1
        z=event(w);key=tuple(sorted(w))
        if z[0] and e is None and key in neg:e=dict(w=w,contrast=neg[key],close=z,previous=clocks(w[:z[0]-1]),current=clocks(w[:z[0]]))
        elif not z[0]:neg[key]=w
    print(json.dumps(dict(hist=h,example=e),sort_keys=True,indent=2))
if __name__=="__main__":run()
