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

def main():
    n=Counter(); ex=None;dur=Counter()
    for w in product(A,repeat=8):
        first=0
        for i,((ct,st),(cb,sb)) in enumerate(zip(updates(w),binary(w)),1):
            xt,xb=reduce(or_,st,0),reduce(or_,sb,0)
            assert ct==(2*cb[0],cb[0]+cb[1],2*cb[1])
            assert (st[0]&5)==sb[0] and (st[2]&5)==sb[1]
            assert one(xt)==one(xb)
            if xt!=xb:
                n["intermediate_set_diff"]+=1
                ex=ex or (w[:i],ct,xt,xb)
            if one(xt):
                assert xt==xb
                if not first:first=i
            n["prefix_checks"]+=1
        n["words"]+=1;n["emitted"]+=bool(first)
        if first:dur[first]+=1
    print(json.dumps(dict(metrics=n,duration=dur,example_mask_difference=ex),indent=2))
if __name__=="__main__":main()
