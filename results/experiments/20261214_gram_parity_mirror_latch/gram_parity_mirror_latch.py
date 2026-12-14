from collections import defaultdict, Counter
from itertools import product
import json

def first(w, nested=True):
    p=0; start=None; both=False
    for i,x in enumerate(w):
        if x==1:continue
        if p==0:start=x;both=False
        p^=1 if x==0 else 2
        both|=p==3
        if p==0 and both and (start==x)==nested:return i+1
    return None

def plain(w):
    return tuple(x for x in w if x!=1)

def run():
    assert first((0,2,2,0))==4 and first((0,2,0,2)) is None
    assert first((0,2,0,2),False)==4
    stats={}; example=None; compact=None
    for n in range(1,10):
        C=Counter(); G=defaultdict(Counter); W={}
        for w in product(range(3),repeat=n):
            t=first(w)
            C["words"]+=1
            C["first_by_n"]+=t is not None
            C["opposite_first_by_n"]+=first(w,False) is not None
            if t:
                assert first(w+(2,0,1,1))==t
                assert first(tuple(2-x for x in w))==t
                assert first((1,)+w)==t+1
            if t is not None and t<n:continue
            if w[-1]==1:continue
            y=t==n
            h=tuple(w.count(k) for k in range(3))
            bc=Counter(zip(w,w[1:]))
            k=(h,w[0],w[-1],tuple(sorted(bc.items())))
            G[k][y]+=1
            if not example and not y in W.get(k,{}) and (not y) in W.get(k,{}):
                example=[W[k][not y],w]
            W.setdefault(k,{})[y]=w
        C["prefix_cells"]=len(G)
        C["mixed_cells"]=sum(len(v)==2 for v in G.values())
        stats[n]=C
    return dict(levels=stats,witness_same_controls=example)
if __name__=="__main__":print(json.dumps(run(),indent=2))
