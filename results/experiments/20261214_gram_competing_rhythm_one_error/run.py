from itertools import product
from collections import Counter,defaultdict
from functools import lru_cache
import json

@lru_cache(None)
def cost(w,p):return len(w)-sum(max(Counter(w[j::p]).values(),default=0) for j in range(p))
def frozen(w,p):
    return [max(w[j:6:p],key=Counter(w[j:6:p]).get) for j in range(p)]
def close(w):
    a=cost(w[:6],2);b=cost(w[:6],3)
    if a!=b:return (0,0,a,b)
    for k in range(7,len(w)+1):
        m,n=cost(w[:k],2),cost(w[:k],3)
        assert m-a in (0,1) and n-b in (0,1)
        if m!=n:return (k,2 if m<n else 3,m,n)
        a,b=m,n
    return (0,0,a,b)
def main():
    stats=Counter();groups=defaultdict(dict);seen=set()
    for w in product(range(3),repeat=10):
        d,p,c2,c3=close(w)
        stats["n"]+=1
        stats["eligible"]+=cost(w[:6],2)==cost(w[:6],3)
        for k in range(6,11):
            a,b,_,_=close(w[:k]); assert (a,b)==((d,p) if 0<d<=k else (0,0))
        assert close(tuple((x+1)%3 for x in w))==(d,p,c2,c3)
        if not d:continue
        stats["closed"]+=1
        u=w[:d];assert abs(c2-c3)==1
        if u in seen:continue
        seen.add(u)
        for j,c in ((2,c2),(3,c3)):
            # Enumeration of every possible periodic pattern, independent of phase maxima.
            assert min(sum(x!=g[i%j] for i,x in enumerate(u)) for g in product(range(3),repeat=j))==c
        a,b=frozen(u,2),frozen(u,3)
        x=sum(v!=a[i%2] for i,v in enumerate(u[6:],6))
        y=sum(v!=b[i%3] for i,v in enumerate(u[6:],6))
        stats["frozen_tie"]+=x==y
        stats["frozen_opposite"]+=(x<y and p==3) or (x>y and p==2)
        stats["p2"]+=p==2
        stats["p3"]+=p==3
        key=(d,cost(u[:6],2),*(u.count(i) for i in range(3)))
        groups[key].setdefault(p,u)
    mixed=[x for x in groups.values() if len(x)>1]
    stats["unique_prefixes"]=len(seen);stats["witness_groups"]=len(groups);stats["mixed"]=len(mixed)
    print(json.dumps(dict(metrics=dict(stats),fixture=mixed[0] if mixed else None),indent=2))
if __name__=="__main__":main()
