from itertools import product
from collections import Counter
import json

def tokenize(path,arrival,frozen):
    armed=None
    a=0
    events=[]
    for i,x in enumerate(path):
        old=a
        if i==arrival:a=1
        if armed is not None:
            e,ref,side=armed
            b=ref if frozen else a
            if x==b:
                assert i>e
                only_anchor=(a!=old and x!=old and not frozen)
                events.append((e,i,side,only_anchor))
                armed=None
        elif abs(x-a)>=2:
            armed=(i,a,1 if x>a else -1)
    return tuple(events)

assert tokenize([-2,1],1,True)==()
assert tokenize([-2,1],1,False)==((0,1,-1,True),)
assert tokenize([-2,0],1,True)==((0,1,-1,False),)
assert tokenize([-2,0],1,False)==()
cnt=Counter()
for w in product(range(-2,3),repeat=5):
    assert tokenize(w,5,True)==tokenize(w,5,False)
    for a in range(6):
        F,L=(tokenize(w,a,k) for k in (True,False))
        cnt["paths_by_clock"]+=1
        cnt["frozen_events"]+=len(F);cnt["live_events"]+=len(L)
        cnt["live_only_anchor_event"]+=sum(x[3] for x in L)
        key=lambda s:{(a,b,c) for a,b,c,_ in s}
        ff,ll=key(F),key(L)
        cnt["different"]+=ff!=ll
        cnt["extra_frozen"]+=len(ff-ll)
        cnt["extra_live"]+=len(ll-ff)
        for k,r in [(True,F),(False,L)]:
            for n in range(1,6):
                assert tokenize(w[:n],a,k)==tuple(e for e in r if e[1]<n)
                cnt["prefix_assertions"]+=1
print(json.dumps(dict(cnt),indent=2))
