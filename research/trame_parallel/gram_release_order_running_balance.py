from itertools import product
from collections import Counter

def classify(sign,width):
    n=len(sign)
    p=[sum(1<<j for j in range(i) if j+width[j]<i) for i in range(n)]
    reach={0}; safe={0}; lo=0
    for m in range(1<<n):
        if m not in reach: continue
        v=sum(sign[i] for i in range(n) if m&(1<<i))
        lo=min(lo,v)
        for i in range(n):
            if m&(1<<i) or (m&p[i])!=p[i]: continue
            z=m|(1<<i)
            reach.add(z)
            if m in safe and v+sign[i]>=0:
                safe.add(z)
    return 'robust' if lo>=0 else 'fragile' if (1<<n)-1 in safe else 'invalid'

def run():
    c=Counter()
    for s in product((-1,1),repeat=6):
        if sum(s): continue
        for w in product((0,2),repeat=6):
            c['n']+=1
            c[classify(s,w)]+=1
            c['nominalBalanced']+=all(sum(s[:i])>=0 for i in range(1,7))
    assert dict(c)=={"n":1280,"fragile":520,"robust":128,"invalid":632,"nominalBalanced":320}
    return c

if __name__=="__main__":
    print(run())
