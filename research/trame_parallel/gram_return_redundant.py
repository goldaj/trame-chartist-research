"""Use survival of an edge deletion to certify route redundancy."""
from itertools import product
from collections import Counter
import json

def reached(e,x,y):
    v={x}
    for _ in range(3):
        v|={b for a,b in e if a in v}
    return y in v

def first(word):
    if not word:return (0,0,0)
    root=word[0];prev=root;arcs=set();out=[0,0,0]
    for i,x in enumerate(word[1:],2):
        if prev!=x:arcs.add((prev,x))
        if x!=root and reached(arcs,x,root):
            if out[0]==0:out[0]=i
            if (x,root) in arcs and not out[1]:out[1]=i
            if not out[2] and all(reached(arcs-{a},x,root) for a in arcs):
                out[2]=i
        prev=x
    return tuple(out)

def audit():
    c=Counter();examples={}
    for s in product(range(4),repeat=7):
        a,b,d=first(s)
        assert not d or 0<a<=d
        assert first(tuple((x+1)%4 for x in s))==(a,b,d)
        if a:c["return_path"]+=1
        if b:c["direct_return"]+=1
        if d:
            c["certified"]+=1
            assert first(s[:d])[-1]==d and first(s[:d-1])[-1]==0
            k="certified_same" if a==d else "certified_delayed"
            c[k]+=1;examples.setdefault(k,s[:d])
        elif a:
            c["path_not_certified"]+=1
            examples.setdefault("path_not_certified",s)
    assert c["certified_delayed"] and c["path_not_certified"]
    return dict(words=4**7,counts=c,witnesses=examples)
if __name__=="__main__":
    print(json.dumps(audit(),sort_keys=True,indent=2))
