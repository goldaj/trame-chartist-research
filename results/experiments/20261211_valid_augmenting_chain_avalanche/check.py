from itertools import product
from collections import deque,Counter
from trame_augment_fixture import min_changes
def bfs(x,y):
    # Independent old matching constructor: choose target positions then left occupants.
    from itertools import combinations, permutations
    n,m=len(x),len(y)-1
    old=None
    for q in range(min(n,m),-1,-1):
        pool=[]
        for lefts in combinations(range(n),q):
            for rights in permutations(range(m),q):
                a=[-1]*n
                for l,r in zip(lefts,rights):
                    if abs(x[l]-y[r])>1:break
                    a[l]=r
                else:pool.append(tuple(a))
        if pool:
            old=max(pool);break
    queue=deque([(m,0)]);seen={m}
    while queue:
        r,d=queue.popleft()
        for l,v in enumerate(x):
            if abs(v-y[r])>1 or old[l]==r:continue
            if old[l]==-1:return (1,d)
            if old[l] not in seen:
                queue.append((old[l],d+1));seen.add(old[l])
    return (0,0)
counts=Counter()
for z in product(range(4),repeat=7):
    for k in range(2,5):
        a,b=z[:3],z[3:3+k]
        o=bfs(a,b)
        assert o==min_changes(a,b),(a,b,o,min_changes(a,b))
        counts[o]+=1
print(sorted(counts.items()))
