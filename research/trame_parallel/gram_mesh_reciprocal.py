"""Repeated versus reciprocated edges across two observed fragments."""
from collections import Counter
from itertools import product
import json
from research.token_grammar.meshconfirm_h1_980 import has, graph
from research.trame_parallel.valid_redundant_density import ids

def parse(x,k):
    fixed=graph(x[:k]);recip=graph(x[:k][::-1])
    out=[0,0,0];anchor=prev=x[k];m=0
    for i,r in enumerate(x[k+1:],k+2):
        m|=ids.get((prev,r),0)
        for j,edges in enumerate((fixed&m,recip&m,m)):
            if not out[j] and has(edges,r,anchor):out[j]=i
        prev=r
    return tuple(out)

def audit():
    c=Counter();examples={}
    for x in product(range(4),repeat=9):
        a,b,d=parse(x,4)
        assert not a or 0<d<=a
        assert not b or 0<d<=b
        if a and b and a==b:k="same_close"
        elif a and b:k="both_different"
        elif a:k="repetition_only"
        elif b:k="reciprocity_only"
        else:k="neither"
        examples.setdefault(k,x);c[k]+=1
    for k,j in (("repetition_only",0),("reciprocity_only",1)):
        w=examples[k];z=parse(w,4)[j]
        assert z and parse(w[:z],4)[j]==z and parse(w[:z-1],4)[j]==0
    return dict(words=4**9,counts=c,
        witnesses={k:examples[k] for k in ("repetition_only","reciprocity_only","both_different") if k in examples})
if __name__=="__main__":
    print(json.dumps(audit(),sort_keys=True,indent=2))
