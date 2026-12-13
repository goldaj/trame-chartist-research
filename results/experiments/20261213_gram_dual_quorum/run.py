from itertools import product
from collections import defaultdict, Counter
import json
def parse(x, dual):
    a=b=0
    out=[]
    for j,s in enumerate(x,1):
        a+=s==1
        b+=s==-1
        if (min(a,b)>=2 if dual else a+b>=4):
            out.append((j,a,b))
            a=b=0
    return tuple(out),(a,b)
hist=defaultdict(set)
c=Counter()
for x in product((-1,0,1), repeat=8):
    r,t=parse(x,True)
    w,u=parse(x,False)
    sig=lambda xs:tuple(j for j,*_ in xs)
    c.update(words=1, dual_emits=bool(r), count_emits=bool(w),
        distinct=sig(r)!=sig(w), dual_events=len(r), count_events=len(w),
        witness_underrep=sum(min(a,b)<2 for _,a,b in w),
        dual_open_disagreement=bool(sum(t)), count_open_disagreement=bool(sum(u)))
    assert sig(r)==sig(parse(tuple(-s for s in x),True)[0])
    for k in range(9):
        assert tuple(p for p in r if p[0]<=k)==parse(x[:k],True)[0]
    hist[(x.count(-1),x.count(1))].add(sig(r))
c['mixed_histogram_buckets']=sum(len(s)>1 for s in hist.values())
c['histogram_buckets']=len(hist)
print(json.dumps(c,sort_keys=True))
