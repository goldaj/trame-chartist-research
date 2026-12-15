from itertools import product
from collections import Counter,defaultdict
import json
def parse(x,mode=0):
    a=b=0; A=[];B=[]
    for i,x in enumerate(x,1):
        a+=x;b+=x
        aa=abs(a)==2;bb=abs(b)==3
        if aa:A.append((i,a//2));a=0
        if bb:B.append((i,b//3));b=0
        if aa and mode==1:b=0
        if bb and mode:a=0
    return A,B
def key(A,B):
    return tuple((tuple(j for j,_ in q),sum(s==1 for _,s in q)) for q in (A,B))
def alignment(A,B):
    return tuple('equal' if d==e else 'opposite' for t,d in B for _,e in A if 0<=t-_<2)
out=Counter();g=defaultdict(Counter)
for w in product((-1,0,1),repeat=9):
    A,B=parse(w)
    r,s=parse(w,1)
    u,v=parse(w,2)
    assert B==v and not s
    out['any_b']+=bool(B);out['reset_both_b']+=bool(s)
    out['different_a_dates']+=tuple(i for i,_ in A)!=tuple(i for i,_ in u)
    out['a_events']+=len(A);out['a_events_after_b_reset']+=len(u);out['b_events']+=len(B)
    z=alignment(A,B)
    out['near_pairs']+=len(z);out['opposite_near_pairs']+=z.count('opposite')
    out['simultaneous']+=len(set(i for i,_ in A)&set(i for i,_ in B))
    g[key(A,B)][z]+=1
    for j in range(len(w)):
        s,t=parse(w[:j])
        assert s==[v for v in A if v[0]<=j] and t==[v for v in B if v[0]<=j]
print(json.dumps(dict(words=3**9,counts=dict(out),states=len(g),ambiguous=sum(len(c)>1 for c in g.values()),
                      ambiguous_words=sum(sum(c.values()) for c in g.values() if len(c)>1)),indent=2))
