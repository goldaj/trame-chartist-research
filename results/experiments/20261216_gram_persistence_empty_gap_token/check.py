from itertools import combinations
from collections import Counter
import json
def state(w):
    count=run=seenmax=completed=0; positions=[]
    for i,b in enumerate(w):
        if b:
            count+=1
            positions.append(i)
            run+=1
            seenmax=max(seenmax,run)
        else:
            completed=max(completed,run)
            run=0
    gap=max((j-i-1 for i,j in zip(positions,positions[1:])),default=0)
    return count,seenmax,gap,completed,run
def brute(w):
    return max((j-i for i in range(len(w)) for j in range(i+1,len(w)+1) if all(w[i:j])),default=0)
N=12;K=9
p=[]
for ix in combinations(range(N),K):
    x=tuple(i in ix for i in range(N)); p.append(x)
out=Counter(); vocab=Counter()
for w in p:
    z=state(w); assert z[1]==brute(w)
    assert z[:3]==state(w[::-1])[:3]
    assert z[1]==max(z[3],z[4])
    vocab[z[1:3]]+=1
    for i,j in combinations(range(N),2):
        if w[i]==w[j]:continue
        y=list(w);y[i],y[j]=y[j],y[i]
        t=state(y)
        out["swaps"]+=1
        out["changed_run"]+=z[1]!=t[1]
        out["changed_gap"]+=z[2]!=t[2]
        out["changed_either"]+=z[1:3]!=t[1:3]
        assert z[0]==t[0]
    for k in range(N+1):
        a,b,c,d,e=state(w[:k])
        assert b==brute(w[:k]) and b==max(d,e)
        if k<N and w[k]: assert state(w[:k+1])[3]==d
        out["prefixes"]+=1
out.update(words=len(p), min_run=min(z[0] for z in vocab),max_run=max(z[0] for z in vocab),classes=len(vocab))
print(json.dumps(dict(out),indent=2))
