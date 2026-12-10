"""Distinguish strict triangle from strict polygon in a lattice."""
from itertools import product,combinations
from collections import Counter
import json
import numpy as np
from research.token_grammar.hullgate_d1_867 import score
def poly(w):
    w=[(x,y) for x,y in w if x or y]
    for a,b in w:
        cross=[a*y-b*x for x,y in w]
        if min(cross)>=0 or max(cross)<=0:return False
    return bool(w)
def oracle(w):
    points=[(x,y) for x,y in w if x or y]
    if not points:return False
    a=np.sort([np.arctan2(y,x) for x,y in points])
    return max(np.diff(np.r_[a,a[0]+2*np.pi]))<np.pi-1e-10
def test(groups):
    hist=Counter();witness=None
    for w in groups:
        a=np.array(w);n=len(w)
        p=poly(w);assert p==oracle(w)
        tr,box,_=score(a[None,:,:])
        tr,box=bool(tr[0]),bool(box[0])
        b=((a.min(0)<0)&(a.max(0)>0)).all()
        assert (n<3 or box==b) and (not tr or p) and (not p or b)
        hist[(int(b),int(p),int(tr))]+=1
        if p and not tr and witness is None:witness=a.tolist()
    return dict(counts={str(k):v for k,v in sorted(hist.items())},polygon_only=witness)
def main():
    grid=[(x,y) for x,y in product((-1,0,1),repeat=2) if x or y]
    pin=[(0,-1),(-1,0),(0,1),(1,0)]
    assert poly(pin) and not score(np.array(pin)[None,:,:])[0][0]
    subsets=(u for n in range(1,9) for u in combinations(grid,n))
    rnd=np.random.default_rng(20261210).integers(-1,2,(1024,8,2))
    print(json.dumps(dict(subsets=test(subsets),random=test(rnd)),indent=2,sort_keys=True))
if __name__=="__main__":main()
