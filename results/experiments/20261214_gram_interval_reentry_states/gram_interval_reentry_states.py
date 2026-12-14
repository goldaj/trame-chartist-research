from itertools import product
from collections import Counter
import json
def step(state,x,i):
    a,e=state
    if e is not None:return state
    if a==0 and abs(x)==2:return x//2,None
    if abs(a)==1 and x*a==-2:return 2*a,None
    if abs(a)==2 and x*a>=0:return a,(i,-a//2)
    return state
def exact(boxes):
    S={(0,None)}
    for i,(l,h) in enumerate(boxes,1):
        S={step(s,x,i) for s in S for x in range(l,h+1)}
    return {e for _,e in S}
def brute(boxes,endpoints=False):
    outcomes=set()
    for x in product(*(sorted({l,h}) if endpoints else range(l,h+1) for l,h in boxes)):
        s=(0,None)
        for i,v in enumerate(x,1):s=step(s,v,i)
        outcomes.add(s[1])
    return outcomes
def run(pool,length):
    E={};C=Counter()
    for boxes in product(pool,repeat=length):
        a,b=exact(boxes),brute(boxes);assert a==b
        z=brute(boxes,True);assert z<=a
        C['cases']+=1
        C['possible_emit']+=any(e is not None for e in a)
        C['certain_emit']+=None not in a
        C['certain_signature']+=len(a)==1 and None not in a
        C['endpoint_incomplete']+=z!=a
        C['endpoint_misses_all_emissions']+=z=={None} and a!=z
        C['endpoint_claims_certain_emit_wrongly']+=None not in z and None in a
        C['endpoint_claims_certain_signature_wrongly']+=len(z)==1 and None not in z and len(a)>1
        if z!=a:E.setdefault('gap',dict(boxes=boxes,exact=sorted(map(str,a)),corner=sorted(map(str,z))))
        if len(z)==1 and None not in z and len(a)>1:E.setdefault('false_certificate',dict(boxes=boxes,exact=sorted(map(str,a)),corner=sorted(map(str,z))))
    return dict(counts=C,examples=E)
if __name__=='__main__':
    pool=((-2,-2),(-2,0),(-2,2),(-1,1),(0,0),(0,2),(2,2))
    print(json.dumps({'primary':run(pool,5),'all_intervals_shorter':run(tuple((a,b) for a in range(-2,3) for b in range(a,3)),4)},indent=2))
