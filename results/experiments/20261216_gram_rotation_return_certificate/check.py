from collections import Counter, deque
from itertools import product,accumulate
from json import dumps
def fast(path):
    n=len(path)
    p=[0,*accumulate(path+path)]
    q=deque(); out=[]
    for j in range(1,2*n):
        while q and p[q[-1]]>=p[j]: q.pop()
        q.append(j)
        while q[0]<=j-n: q.popleft()
        if j>=n:out.append(p[q[0]]-p[j-n])
    assert len(out)==n
    return out
out={}
for name,alpha in (("binary",(-1,1)),("ternary",(-1,0,1))):
    c=Counter()
    for n in range(1,9):
        for x in product(alpha,repeat=n):
            f=fast(x)
            assert f==[min(accumulate(x[j:]+x[:j])) for j in range(n)]
            for a in range(1,5):
                k=sum(m<=-a for m in f)
                if sum(x)<=-a:
                    assert k==n
                    c["endpoint_returns"]+=1
                else:
                    c[["none","some","all"][0 if k==0 else 2 if k==n else 1]]+=1
    out[name]=dict(c)
assert fast((-1,-1,1,1))==[-2,-1,0,-1]
print(dumps(out,indent=2))
