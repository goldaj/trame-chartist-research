from collections import Counter
from itertools import product
import json

STEPS=((1,0),(0,1),(1,1),(1,-1),(-1,1),(-1,-1))
H=4
def emit(s,i):
    return (i,1 if s>0 else -1) if abs(s)>=H else None

def analyze(word):
    x=y=0
    pending={0}
    outcomes=set()
    a=b=lo=hi=0
    fixed=atomic=None
    certificate=None
    undecidable=False
    for i,(dx,dy) in enumerate(word,1):
        m=x*dy-y*dx
        q=dx*dy
        next_states={s+m+r for s in pending for r in (-q,q)}
        pending=set()
        for v in next_states:
            hit=emit(v,i)
            if hit is None:pending.add(v)
            else:outcomes.add(hit)
        a+=m+q;b+=m
        fixed=fixed or emit(a,i)
        atomic=atomic or emit(b,i)
        lo+=m-abs(q);hi+=m+abs(q)
        if certificate is None and not undecidable:
            if lo>=H:certificate=(i,1)
            elif hi<=-H:certificate=(i,-1)
            elif lo<=-H or hi>=H:undecidable=True
        x+=dx;y+=dy
    if pending:outcomes.add(None)
    assert outcomes and fixed in outcomes
    exp=next(iter(outcomes)) if len(outcomes)==1 else None
    assert certificate==exp and undecidable==(len(outcomes)>1)
    return outcomes,fixed,atomic

def run():
    out=Counter()
    witness={}
    for W in product(STEPS,repeat=6):
        outcomes,x,a=analyze(W)
        u=len(outcomes)==1
        out["words"]+=1
        out["robust_close"]+=int(u and None not in outcomes)
        out["robust_silence"]+=int(outcomes=={None})
        out["ambiguous"]+=int(not u)
        out["ambiguous_with_silence"]+=int(not u and None in outcomes)
        hits=[k for k in outcomes if k is not None]
        out["ambiguous_sign"]+=int(len({s for _,s in hits})>1)
        out["ambiguous_time"]+=int(len({i for i,_ in hits})>1)
        out["serial_emits_ambiguous"]+=int(x is not None and not u)
        out["atomic_emits_ambiguous"]+=int(a is not None and not u)
        out["atomic_impossible"]+=int(a not in outcomes)
        out["atomic_diff_robust"]+=int(u and a not in outcomes)
        if not u and x is not None and "order" not in witness:
            witness["order"]=dict(word=W,possibilities=sorted(map(str,outcomes)),serial=x,atomic=a)
        if all(dx*dy==0 for dx,dy in W):
            assert u and x==a
            out["control_single_axis"]+=1
    assert out["words"]==out["robust_close"]+out["robust_silence"]+out["ambiguous"]
    return dict(counts=dict(out),witness=witness)

if __name__=="__main__":
    print(json.dumps(run(),indent=2))
