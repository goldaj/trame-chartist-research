from itertools import product, permutations, accumulate
from collections import Counter
from functools import lru_cache
from math import factorial, prod

W=6
F=factorial(W)
signs=[s for s in product((-1,1),repeat=W) if not sum(s)]
orders=list(permutations(range(W)))
safe=[[min(accumulate(s[i] for i in o))>=0 for s in signs] for o in orders]

@lru_cache(None)
def ways(a,b,v):
    if v<0:return 0
    if a+b==0:return 1
    return (a*ways(a-1,b,v+1) if a else 0)+(b*ways(a,b-1,v-1) if b else 0)

def gridcheck(k):
    flips=set(); tie=0
    for z in product((0,2),repeat=W):
        h=[i+a for i,a in enumerate(z)]
        allowed=[j for j,o in enumerate(orders) if all(all(h[l]>=i for l in o[m+1:]) for m,i in enumerate(o))]
        g=Counter()
        for x in product(*(range(i*k,r*k+1) for i,r in enumerate(h))):
            a={}
            for i,v in enumerate(x):a.setdefault(v,[]).append(i)
            g[tuple(tuple(a[q]) for q in sorted(a))]+=1
        den=sum(g.values())*F
        for si,s in enumerate(signs):
            b1=2*sum(safe[i][si] for i in allowed)-len(allowed)
            b2=0
            for groups,count in g.items():
                v=0
                res=F//prod(factorial(len(group)) for group in groups)
                for group in groups:
                    a=sum(s[i]>0 for i in group);b=len(group)-a
                    res*=ways(a,b,v)
                    v+=a-b
                    if not res:break
                b2+=res*count
            b2=b2*2-den
            if b1*b2<0:flips.add((z,si))
            tie+=(b1==0)!=(b2==0)
    return flips,tie

if __name__=="__main__":
    a,z=gridcheck(1)
    assert len(a)==35 and z==56
    for k in (2,3):
        b,z=gridcheck(k)
        assert len(b)==37 and z==56 and a<=b
        print(k,len(b),len(a&b),z)
