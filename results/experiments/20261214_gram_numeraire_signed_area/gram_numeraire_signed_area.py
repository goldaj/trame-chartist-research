from itertools import product,accumulate
from collections import Counter
import json
def area(a,b):
    A=B=0;r=[0]
    for x,y in zip(a,b):
        r.append(r[-1]+A*y-B*x)
        A+=x;B+=y
    return tuple(r)
def first(r):
    return next(((i,int(x>0)-int(x<0)) for i,x in enumerate(r) if abs(x)>=2),None)
def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))
def run():
    C=Counter();E={}
    W=list(product((-1,0,1),repeat=3))
    for a,b,c in product(W,repeat=3):
        ac,bc=sub(a,c),sub(b,c)
        x=area(a,b);z=area(ac,bc);p=area(a,c);q=area(b,c)
        assert tuple(u-v+w for u,v,w in zip(x,p,q))==z
        assert tuple(accumulate(sub(a,b)))==tuple(accumulate(sub(ac,bc)))
        u,v=first(x),first(z);C['cases']+=1
        C['changed']+=u!=v;C['emits_base']+=bool(u);C['emits_changed']+=bool(v)
        if bool(u)!=bool(v):C['membership_changes']+=1
        if u and v:
            C['source_and_shift_emit']+=1;C['sign_changes']+=u[1]!=v[1];C['dates_change']+=u[0]!=v[0]
            if u[1]!=v[1]:E.setdefault('sign_reversal',dict(A=a,B=b,C=c,spread=sub(a,b),area_before=x,area_after=z,event_before=u,event_after=v))
        for t in range(4):
            assert area(ac[:t],bc[:t])==z[:t+1]
            assert first(z[:t+1])==(v if v and v[0]<=t else None)
            C['prefixes']+=1
    return dict(counts=C,examples=E)
if __name__=='__main__':print(json.dumps(run(),indent=2))
