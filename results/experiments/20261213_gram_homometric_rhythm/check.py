from collections import Counter, defaultdict
from itertools import combinations, product

def pair(x):
    return tuple(sorted(b-a for a,b in combinations(x,2)))
def mirror(x):
    return tuple(17-v for v in x[::-1])
def triple(x):
    return Counter(tuple(sorted((b-a,c-b))) for a,b,c in combinations(x,3))
def online(events):
    seen=[];total=Counter();out=[]
    for i,yes in enumerate(events):
        if yes:
            for a,b in combinations(seen,2):
                total[tuple(sorted((b-a,i-b)))]+=1
            seen.append(i)
        out.append(total.copy())
    return out
A=(0,1,4,10,12,17);B=(0,1,8,11,13,17)
assert pair(A)==pair(B) and A not in {B,mirror(B)}
assert triple(A)[1,3]==1 and triple(B)[1,3]==0
group=defaultdict(set)
for x in combinations(range(1,17),4):
    x=(0,*x,17)
    key=min(x,mirror(x))
    group[pair(key)].add(key)
    a=[int(i in x) for i in range(18)]
    trace=online(a)
    for k in (3,7,9,13):
        b=a[:k+1]+[1]*(17-k)
        assert trace[:k+1]==online(b)[:k+1]
    assert trace[-1]==triple(x)
collision=[v for v in group.values() if len(v)>1]
ident=lambda x:tuple(sorted(triple(x).items()))
print(len(group),sum(map(len,group.values())),[len(v) for v in collision],
      sum(len({ident(x) for x in v})==len(v) for v in collision),
      sum(len({triple(x)[1,3] for x in v})==len(v) for v in collision))
