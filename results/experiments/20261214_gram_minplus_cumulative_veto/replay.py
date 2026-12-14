from itertools import product
from functools import reduce
from operator import or_
from collections import Counter
import json
A=(-1,0,1)
def emit(a,x):return abs(a-x) if a else 0
def one(b):return b!=0 and (b&(b-1))==0

def updates(w):
    cost=[emit(w[0],x) for x in A];start=[1,2,4]
    yield tuple(cost),tuple(start)
    for a in w[1:]:
        c=[];s=[]
        for x in A:
            q=[v+2*abs(p-x)+emit(a,x) for p,v in zip(A,cost)]
            z=min(q);c.append(z);s.append(reduce(or_,(start[i] for i,v in enumerate(q) if v==z),0))
        cost,start=c,s
        yield tuple(c),tuple(s)

def binary(w):
    cost=[emit(w[0],x)//2 for x in (-1,1)]
    start=[1,4]
    yield tuple(cost),tuple(start)
    for a in w[1:]:
        c=[];s=[]
        for i,x in enumerate((-1,1)):
            q=[v+2*(j!=i)+emit(a,x)//2 for j,v in enumerate(cost)]
            z=min(q);c.append(z);s.append(reduce(or_,(start[j] for j,v in enumerate(q) if v==z),0))
        cost,start=c,s
        yield tuple(c),tuple(s)

def guard(w):
    s=0;seen=set()
    for i,x in enumerate(w,1):
        s+=x
        if abs(s)==3:
            at=i+1 if i<len(w) else 0
            mark=at*(1 if s>0 else -1)
            ban=(-2 if s>0 else 2) in seen
            return mark*(not ban),mark,ban
        if abs(s)==2:seen.add(s)
    return 0,0,False

def direct(w):
    for j,(c,b) in enumerate(binary(w),1):
        a=b[0]|b[1]
        if a in (1,4):return j*(a==4 or -1)
    return 0

def main():
    n=Counter();ex=aux=None;veto_at=Counter()
    for w in product(A,repeat=10):
        g,b,ban=guard(w);d=direct(w)
        if g!=d:raise AssertionError((w,g,d,b,ban))
        n["words"]+=1;n["emitted"]+=bool(g);n["simple"]+=bool(b)
        if b and not g:
            n["veto"]+=1;veto_at[abs(b)]+=1
            q=w[:abs(b)]
            if ex is None or len(q)<len(ex):ex=q
        if b and g and (aux is None or abs(b)<abs(aux[1])):aux=(w[:abs(b)],b)
    print(json.dumps(dict(metrics=n,veto_time=veto_at,minimal_veto=ex,passing=aux),indent=2))
if __name__=="__main__":main()
