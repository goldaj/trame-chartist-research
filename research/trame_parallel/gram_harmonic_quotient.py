"""Lossless and frugal quotient features at a root-certified boundary."""
from collections import defaultdict,Counter
from itertools import product
from research.trame_parallel.gram_harmonic_roots import first
import json
G=(1,-1,-1,1)

def quotient(x):
    a=list(x);q=[0]*(len(a)-3)
    for i in range(len(a)-1,2,-1):
        q[i-3]=a[i]
        for j,g in enumerate(G):
            a[i-3+j]-=q[i-3]*g
    assert not any(a)
    out=[0]*len(x)
    for i,k in enumerate(q):
        for j,g in enumerate(G):
            out[i+j]+=k*g
    assert tuple(out)==tuple(x)
    return tuple(q)

def pack(q):
    sign=lambda x:(x>0)-(x<0)
    return (sign(sum(q)),max(map(abs,q),default=0),
            sum(a*b<0 for a,b in zip(q,q[1:])),sum(x!=0 for x in q))

def audit():
    groups=defaultdict(set);words=set();examples={};c=Counter()
    for x in product((-1,0,1),repeat=9):
        j=first(x)[-1]
        if not j:continue
        word=x[:j]
        if word in words:continue
        words.add(word);q=quotient(word);f=pack(q)
        g=(j,sum(k!=0 for k in word),word[-1])
        groups[g].add(f);examples.setdefault((g,f),word)
        rev=quotient(word[::-1])
        assert rev==q[::-1] and pack(rev)==f
    for g,v in groups.items():
        c["base_groups"]+=1
        c["distinguished_base_groups"]+=len(v)>1
        c["enriched_groups"]+=len(v)
    key=min(g for g,v in groups.items() if len(v)>1)
    pair=[dict(word=examples[(key,f)],quartet=f,quotient=quotient(examples[(key,f)]))
          for f in sorted(groups[key])[:2]]
    return dict(unique_prefixes=len(words),counts=c,example_base_key=key,examples=pair)
if __name__=="__main__":
    print(json.dumps(audit(),sort_keys=True,indent=2))
