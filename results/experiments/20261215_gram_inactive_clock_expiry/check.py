from itertools import product,combinations
from collections import Counter
import json
def parse(x,H,A):
    p=[];t=0;e=[];l=[];n=0
    for i,b in enumerate(x,1):
        t+=bool(b)
        while p and (i-p[0][0]>H or t-p[0][1]>A):p.pop(0);n+=1
        if not b:continue
        if not p or p[0][2]==b:p.append((i,t,b))
        else:
            j,s,a=p.pop(0)
            e.append((t,b));l.append(i-j)
    assert t==n+2*len(e)+len(p)
    return e,l
out=Counter();examples={}
for y in product((-1,1),repeat=6):
    for i,j in combinations(range(8),2):
        it=iter(y);x=tuple(0 if k==i or k==j else next(it) for k in range(8))
        for name,H,A in [('calendar',3,99),('activity',99,3),('hybrid',5,3),('none',99,99)]:
            e,l=parse(x,H,A);b,_=parse(y,H,A)
            diff=e!=b
            if name in ('activity','none'):assert not diff
            out[name+'_change']+=diff;out[name+'_count_change']+=len(e)!=len(b)
            out[name+'_over3_count']+=sum(k>3 for k in l)
            out[name+'_over5_count']+=sum(k>5 for k in l)
            out[name+'_events']+=len(e)
            if diff:examples.setdefault(name,(x,e,b))
            for z in range(len(x)):
                v,r=parse(x[:z],H,A)
                assert v==[q for q in e if q[0]<=sum(a!=0 for a in x[:z])]
                assert r==l[:len(r)]
assert parse([1,0,0,0,0,0,-1],99,3)[0]==[(2,-1)] and not parse([1,0,0,0,0,0,-1],5,3)[0]
print(json.dumps(dict(words=2**6*28,counts=dict(out),examples=examples),indent=2))
