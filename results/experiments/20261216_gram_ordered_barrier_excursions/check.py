from itertools import product
from collections import Counter, defaultdict
from json import dumps

def parse(path):
    z=s=age=0
    out=[]
    for d in path:
        z+=d
        age+=1
        if abs(z)>=2 and s==0:
            s=(1 if z>0 else -1)
        if z==0:
            if s: out.append((s,age))
            s=age=0
    return tuple(out)
def tokens(q):
    signs=tuple(s for s,_ in q)
    return sum(s>0 for s in signs),len(signs),sum(a!=b for a,b in zip(signs,signs[1:]))
out={}
for n in range(4,13):
    d=defaultdict(set); nc=Counter(); order=Counter(); compared=0
    for p in product((-1,1),repeat=n):
        q=parse(p)
        assert all(age>=4 for _,age in q)
        assert sum(age for _,age in q)<=len(p)
        assert all(parse(p[:j])==q[:len(parse(p[:j]))] for j in range(len(p)))
        a,m,s=tokens(q)
        d[(a,m)].add(s)
        nc[a,m]+=1;order[a,m,s]+=1
        if m>=2:
            sortedq=tuple(zip(sorted(x for x,_ in q),(age for _,age in q)))
            assert tokens(sortedq)[:2]==(a,m)
            compared+=s!=tokens(sortedq)[2]
    out[n]={"paths":2**n,"unigram":len(nc),"alternation":len(order),"count_collision_paths":sum(nc[k] for k,v in d.items() if len(v)>1),"rotation_sort_changed":compared}
def realize(word):
    return tuple(d for s in word for d in (s,s,-s,-s))
for m in range(4):
    for w in product((-1,1),repeat=m):
        assert tuple(s for s,l in parse(realize(w)))==w
assert tokens(parse(realize((1,1,-1))))==(2,3,1)
assert tokens(parse(realize((1,-1,1))))==(2,3,2)
assert not parse([1,1,-1])
print(dumps(out,indent=2))
