"""Partial matching state for HALLMATCH, with an independent subset audit."""
from itertools import combinations
from random import Random
from collections import Counter
import json
from research.token_grammar.hall_h1_958 import closure

def edges(b,w,k):
    up=[i for i in range(k) if b[i]>0];dn=[i for i in range(k) if b[i]<0]
    return up,dn,[tuple(j for j in dn if abs(i-j)<=4 and abs(abs(b[i])-abs(b[j]))<=1 and w[i]==w[j]) for i in up]

def maximum(adj):
    used={}
    def augment(i,seen):
        for j in adj[i]:
            if j in seen:continue
            seen.add(j)
            if j not in used or augment(used[j],seen):
                used[j]=i;return True
        return False
    return sum(augment(i,set()) for i in range(len(adj)))

def main():
    rng=Random(20261210); counts=Counter();first=None;greedy_example=None
    for _ in range(4096):
        b=tuple(rng.choice((-3,-2,-1,0,1,2,3)) for i in range(8));w=tuple(rng.randrange(2) for i in range(8))
        hit=0
        for k in range(1,9):
            u,v,g=edges(b,w,k)
            m=maximum(g)
            d=max(len(s)-len(set().union(*(set(g[i]) for i in s))) for j in range(len(u)+1)
                  for s in combinations(range(len(u)),j))
            assert m==len(u)-d
            deficit=len(u)+len(v)-2*m
            unresolved=abs(len(u)-len(v))
            used=set()
            for row in g:
                p=next((x for x in row if x not in used),None)
                if p is not None:used.add(p)
            zero=sum(not r for r in g)+sum(all(j not in r for r in g) for j in v)
            counts["prefixes"]+=1
            if len(used)<m:
                counts["greedy_fails"]+=1
                if greedy_example is None:greedy_example=[b[:k],w[:k],m,len(used)]
            if not unresolved and not zero and deficit:
                counts["invisible_deficit"]+=1
                if first is None:first=[b[:k],w[:k],g,deficit]
            if not hit and not deficit and len(u)>=2 and len(u)==len(v):hit=k
        assert hit==closure(b,w,"full")
        if hit:assert hit==closure(b[:hit]+(1,1),w[:hit]+(0,0),"full")
        counts["boundaries"]+=bool(hit)
    assert first and greedy_example
    print(json.dumps(dict(counts=counts,hidden=first,greedy=greedy_example),indent=2,sort_keys=True))
if __name__=="__main__":main()
