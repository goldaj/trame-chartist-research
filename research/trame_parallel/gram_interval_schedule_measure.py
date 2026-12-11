from itertools import product, permutations
from math import factorial, prod
from collections import Counter
import json

def kernel(width):
    n=len(width);f=factorial(n)
    upper=[i+w for i,w in enumerate(width)]
    legal=[]
    for o in permutations(range(n)):
        t=0
        for i in o:
            t=max(t,i)
            if t>upper[i]:break
        else:legal.append(o)
    scale=prod(w+1 for w in width)*f
    weights=Counter()
    for x in product(*(range(i,nxt+1) for i,nxt in enumerate(upper))):
        buckets={}
        for i,z in enumerate(x):buckets.setdefault(z,[]).append(i)
        groups=[buckets[k] for k in sorted(buckets)]
        weight=f//prod(factorial(len(g)) for g in groups)
        for blocks in product(*(permutations(g) for g in groups)):
            weights[sum(blocks,())]+=weight
    assert sum(weights.values())==scale and set(legal)==set(weights)
    return legal,weights,scale

def votes(sign,legal,weights,scale):
    from itertools import accumulate
    valid=[o for o in legal if min(accumulate(sign[i] for i in o))>=0]
    return len(valid), len(legal), sum(weights[o] for o in valid), scale

def run():
    c=Counter()
    for w in product((0,2),repeat=6):
        l,z,r=kernel(w)
        for s in product((-1,1),repeat=6):
            if sum(s):continue
            a,b,c1,d=votes(s,l,z,r)
            g,h=2*a-b,2*c1-d
            c["n"]+=1;c["fragile"]+=0<a<b
            c["strict_disagree"]+=g*h<0
            c["order_positive_time_negative"]+=g>0>h
            c["time_positive_order_negative"]+=h>0>g
            c["tie_change"]+=(g==0)!=(h==0)
    assert dict(c)=={k:v for k,v in {"n":1280,"fragile":520,"strict_disagree":35,"order_positive_time_negative":17,"time_positive_order_negative":18,"tie_change":56}.items() if k!='example'}
    assert votes((-1,1,1,1,-1,-1),*kernel((2,2,0,0,0,0)))==(5,8,1920,6480)
    return c

if __name__=="__main__":
    print(run())
