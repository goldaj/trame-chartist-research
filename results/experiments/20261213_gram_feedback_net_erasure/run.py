from itertools import product, permutations, combinations
from functools import lru_cache
import json

def helpers(n):
    edges=list(combinations(range(n),2))
    loc={e:i for i,e in enumerate(edges)}
    def bit(i,j):
        return 1<<(2*loc[tuple(sorted((i,j)))]+int(i>j))
    cyc=[]
    for k in range(3,n+1):
        for S in combinations(range(n),k):
            for rest in permutations(S[1:]):
                P=(S[0],)+rest
                cyc.append(sum(bit(i,j) for i,j in zip(P,P[1:]+P[:1])))
    def via_cycles(m):
        present=[c for c in cyc if m&c==c]
        if not present:return (False,False)
        shared=present[0]
        for c in present[1:]:shared &= c
        return (True, shared==0)
    @lru_cache(maxsize=None)
    def via_graph(m):
        adj=[[] for _ in range(n)]
        deg=[0]*n
        for i,j in permutations(range(n),2):
            if bit(i,j)&m:
                adj[i].append(j);deg[j]+=1
        ready=[i for i in range(n) if deg[i]==0]
        count=0
        while ready:
            i=ready.pop(); count+=1
            for j in adj[i]:
                deg[j]-=1
                if deg[j]==0:ready.append(j)
        return count<n
    def check(m):
        val=via_cycles(m)
        assert val==(via_graph(m),via_graph(m) and all(via_graph(m^(1<<k)) for k in range(2*len(edges)) if m&(1<<k)))
        return val
    def masks(w):
        count=[0]*len(edges)
        m=0
        for a,b in zip(w,w[1:]):
            if a!=b:
                i=loc[tuple(sorted((a,b)))]; count[i]+=1 if a<b else -1
                m &= ~(3<<(2*i))
                if count[i]!=0:m |= 1<<(2*i+int(count[i]<0))
            yield m
    return edges,masks,check

def run():
    e,_,C=helpers(4)
    h=[0,0]
    for q in product(range(3),repeat=len(e)):
        a,b=C(sum(1<<(2*j+v-1) for j,v in enumerate(q) if v));h[0]+=a;h[1]+=b
    assert h[1]==0
    e,M,C=helpers(5)
    fixture=(0,1,2,0,3,4,0)
    appended=fixture+(2,)
    assert C(list(M(fixture))[-1])==(True,True)
    assert C(list(M(appended))[-1])==(True,False)
    hist={}
    hits={}
    for w in product(range(5),repeat=7):
        states=[C(m) for m in M(w)]
        first=next((k for k,(a,b) in enumerate(states,2) if a),None)
        robust=next((k for k,(a,b) in enumerate(states,2) if b),None)
        hist[str(first)]=hist.get(str(first),0)+1
        hits[str(robust)]=hits.get(str(robust),0)+1
        if robust:
            assert list(M(w[:robust]))==list(M(w))[:robust-1]
    return dict(graphs4=3**6,cyclic4=h[0],robust4=h[1],words5_7=5**7,
                first_cycle=hist,first_robust=hits,cancellation_fixture=True)
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
