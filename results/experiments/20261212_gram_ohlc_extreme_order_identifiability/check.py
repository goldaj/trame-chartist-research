from itertools import product
from collections import Counter

def possible(l,h,o,c):
    out=set()
    for n in range(5):
        for seq in product((l,h),repeat=n):
            full=(o,*seq,c)
            seen=tuple(x for x in full if x in (l,h))
            if len(set(seen))==2:
                out.add((seen[0],seen[-1]))
    assert out
    return out

if __name__=="__main__":
    counts=Counter()
    for l,h in ((l,h) for l in range(5) for h in range(l+1,5)):
        for o,c in product(range(l,h+1),repeat=2):
            z=possible(l,h,o,c)
            a={x for x,y in z};b={y for x,y in z}
            assert a==({o} if o in (l,h) else {l,h})
            assert b==({c} if c in (l,h) else {l,h})
            counts[len(a)==1,len(b)==1]+=1
    assert possible(0,4,2,4)=={(0,4),(4,4)}
    assert possible(0,4,2,3)==set(product((0,4),repeat=2))
    print(sum(counts.values()),dict(counts))
