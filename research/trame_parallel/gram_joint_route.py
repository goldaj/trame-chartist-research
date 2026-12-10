"""When separate edge-support tests do not certify a single common route."""
from collections import Counter
import json
from itertools import product
from research.token_grammar.meshconfirm_h1_980 import has, graph
from research.trame_parallel.valid_redundant_density import ids

def parse(w,k=4):
    p=graph(w[:k]); r=graph(w[:k][::-1]); a=0
    start=prev=w[k]; mark=[0]*4
    for j,x in enumerate(w[k+1:],k+2):
        a|=ids.get((prev,x),0)
        direct=has(a&p,x,start);reverse=has(a&r,x,start);joint=has(a&p&r,x,start)
        assert not joint or direct and reverse
        for i,b in enumerate((direct,reverse,direct and reverse,joint)):
            if not mark[i] and b:mark[i]=j
        prev=x
    return tuple(mark)

def main():
    c=Counter();e={}
    for w in product(range(4),repeat=9):
        a,b,d,j=parse(w)
        assert not j or 0<d<=j
        cat="joint_at_first" if j and j==d else "joint_later" if j else "pair_only" if d else "never_pair"
        c[cat]+=1
        e.setdefault(cat,w)
    assert c["joint_at_first"]
    for k in ("pair_only","joint_later","joint_at_first"):
        if k not in e:continue
        w=e[k];m=parse(w)
        for i,p in enumerate(m):
            if p:assert parse(w[:p])[i]==p and parse(w[:p-1])[i]==0
    print(json.dumps({"counts":dict(c),"examples":{k:[w,parse(w)] for k,w in e.items() if k!="never_pair"},"n":sum(c.values())},sort_keys=True,indent=2))
if __name__=="__main__":main()
