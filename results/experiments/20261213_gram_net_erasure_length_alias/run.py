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
    pairs,masks,check=helpers(5)
    loc={e:i for i,e in enumerate(pairs)}
    graph_count=0
    for v in product(range(3),repeat=len(pairs)):
        if sum(i!=0 for i in v)>5:
            continue
        graph_count+=1
        m=sum(1<<(2*j+z-1) for j,z in enumerate(v) if z)
        assert not check(m)[1]
    @lru_cache(maxsize=None)
    def robust(m):
        return check(m)[1]
    def first(w):
        raw=seen=0
        a=b=0
        for k,((u,v),m) in enumerate(zip(zip(w,w[1:]),masks(w)),2):
            if u!=v:
                j=loc[tuple(sorted((u,v)))]
                if not seen&(1<<j):
                    seen |= 1<<j; raw |= 1<<(2*j+int(u>v))
            if not a and m.bit_count()>=6 and robust(m):a=k
            if not b and raw.bit_count()>=6 and robust(raw):b=k
        return a,b
    hist={}; witness={}
    for w in product(range(5),repeat=8):
        a,b=first(w)
        assert ((a if a<8 else 0)==(b if b<8 else 0))
        key=f"{a},{b}"
        hist[key]=hist.get(key,0)+1
        if a!=b and key not in witness:witness[key]=w
    return dict(graphs_up_to_five_arcs=graph_count,words_8=5**8,first_closure_pair=hist,
                first_difference_witness=witness)
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
