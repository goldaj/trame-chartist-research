from itertools import product, accumulate
from collections import defaultdict, Counter
import json

def emit(w, adaptive):
    peak=trough=0
    debt_up=debt_dn=None
    for i,x in enumerate(accumulate(w),1):
        peak=max(peak,x)
        trough=min(trough,x)
        if debt_up is None and peak-x>=2: debt_up=x
        if debt_dn is None and x-trough>=2: debt_dn=x
        if adaptive and debt_up is not None: debt_up=min(debt_up,x)
        if adaptive and debt_dn is not None: debt_dn=max(debt_dn,x)
        pos=debt_up is not None and x-debt_up>=2
        neg=debt_dn is not None and debt_dn-x>=2
        if pos or neg: return i,int(pos)-int(neg)
    return 0,0

def key(w):
    x=[0,*accumulate(w)]
    return w.count(-1),w.count(0),w.count(1),min(x),max(x),x[-1]

def main():
    stats=Counter()
    groups=defaultdict(dict)
    for w in product((-1,0,1),repeat=8):
        a,b=emit(w,True),emit(w,False)
        groups[key(w)].setdefault(a,w)
        stats["n"]+=1
        stats["dynamic_closure"]+=a[0]>0
        stats["frozen_closure"]+=b[0]>0
        stats["shift"]+=a[0]>0 and b[0]>0 and a[0]!=b[0]
        stats["dynamic_only"]+=a[0]>0 and b[0]==0
        stats["direction_diff_both"]+=a[0]>0 and b[0]>0 and a[1]!=b[1]
        stats["simultaneous"]+=a[0]>0 and a[1]==0
        assert not b[0] or 0<a[0]<=b[0]
        for mode,(date,sign) in ((True,a),(False,b)):
            assert emit(tuple(-z for z in w),mode)==(date,-sign)
            for k in range(1,9):
                assert emit(w[:k],mode)==((date,sign) if 0<date<=k else (0,0))
        if max(w)<=0 or min(w)>=0: assert a==b==(0,0)
    stats["duration_content_classes"]=len(groups)
    stats["ambiguous_date_sign"]=sum(len(g)>1 for g in groups.values())
    stats["ambiguous_closure_presence"]=sum((0,0) in g and len(g)>1 for g in groups.values())
    fixture=next(dict(neither=g[(0,0)],closes=w,output=r) for g in groups.values()
                 if (0,0) in g for r,w in g.items() if r[0])
    assert key(tuple(fixture['neither']))==key(tuple(fixture['closes']))
    print(json.dumps(dict(metrics=dict(stats),fixture=fixture),indent=2))
if __name__=="__main__":main()
