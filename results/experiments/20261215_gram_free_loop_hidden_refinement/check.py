from itertools import product,accumulate
from collections import Counter
import json

def words(w,clock):
    h=0;a=[0];last={0:0};v=[None,None]
    for i,x in enumerate(w,1):
        h+=x;a.append(h)
        if h in last:
            q=[v0-h for v0 in a[last[h]+1:i]]
            if q:
                s=sum(q);g=int(s>0)-int(s<0)
                if v[1] is None:v[1]=(g,clock[i-1])
                if v[0] is None and min(q)<0<max(q):v[0]=(g,clock[i-1])
        last[h]=i
    return tuple(v)

def refine(w):
    a=[];t=[]
    for i,x in enumerate(w,1):
        y=[x] if abs(x)<2 else [x//2,x//2]
        a.extend(y);t.extend([i]*len(y))
    return a,t

c=range(1,7);N=[Counter(),Counter()]
for w in product(range(-2,3),repeat=6):
    k,t=refine(w);A=words(w,c);B=words(k,t)
    assert sum(w)==sum(k) and sum(map(abs,w))==sum(map(abs,k))
    ends=[i for i in range(len(t)) if i==len(t)-1 or t[i]!=t[i+1]]
    C=list(accumulate(k));assert [C[i] for i in ends]==list(accumulate(w))
    mirror=words([-x for x in k],t)
    assert mirror==tuple((-r[0],r[1]) if r is not None else None for r in B)
    for j in c:
        u,v=refine(w[:j]);F=words(u,v)
        assert F==tuple(x if x is not None and x[1]<=j else None for x in B)
    for a,b,n in zip(A,B,N):
        n["cases"]+=1;n["coarse_present"]+=a is not None;n["refined_present"]+=b is not None
        n["coarse_zero_area"]+=a is not None and a[0]==0;n["refined_zero_area"]+=b is not None and b[0]==0
        n["created"]+=a is None and b is not None;n["lost"]+=a is not None and b is None
        n["prefix_checks"]+=6
        if a is not None and b is not None:
            n["sign_change"]+=a[0]!=b[0];n["sign_inversion"]+=a[0]*b[0]<0
            n["close_earlier"]+=b[1]<a[1];n["close_later"]+=b[1]>a[1]
print(json.dumps(dict(zip(["strict","free"],map(dict,N))),indent=2))
