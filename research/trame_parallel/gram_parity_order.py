"""Ordered pair parity versus co-occurrence, without constructing raw words."""
from collections import Counter
from itertools import product
import json

def scan(word):
    a=b=u=v=c=0
    close=[0,0,0]
    for i,k in enumerate(word,1):
        x,y=k>>1,k&1
        u^=a&y;v^=b&x
        c^=x&y;a^=x;b^=y
        assert (u^v)==((a&b)^c)
        if i>=4 and a==b==0:
            checks=(bool(u and v),bool(u!=v),bool(c))
            for j,g in enumerate(checks):
                if g and not close[j]:close[j]=i
    return tuple(close),(a,b,c,u,v)

def audit():
    groups={};example=None;n=[0,0,0]
    for w in product(range(4),repeat=7):
        a,b=scan(w)
        assert a[1]==a[2]
        for j,k in enumerate(a):n[j]+=bool(k)
        if a[0]:
            p=a[0];assert scan(w[:p])[0][0]==p and not scan(w[:p-1])[0][0]
        if b[:3]!=(0,0,0):continue
        key=tuple(w.count(k) for k in range(4))
        v=bool(b[-1] and b[-2])
        other=groups.get((key,not v))
        if other is not None and example is None:example=[w,other]
        groups.setdefault((key,v),w)
    assert example is not None
    return dict(words=4**7,closures=dict(joint_odd=n[0],asymmetry=n[1],overlap=n[2]),
                matched_histogram_examples=example, example_states=[scan(w)[1] for w in example])
if __name__=="__main__":
    print(json.dumps(audit(),sort_keys=True,indent=2))
