"""Audit whether the first BRAIDSQUARE boundary yields a unique content word."""
from itertools import product,combinations
from random import Random
from collections import Counter
import json
from research.trame_parallel.gram_braidsquare import boundary,track
def reads(w):
    n=len(w)//2
    m=Counter()
    for part in combinations(range(1,len(w)),n-1):
        a={0,*part}
        x=tuple(v for k,v in enumerate(w) if k in a)
        y=tuple(v for k,v in enumerate(w) if k not in a)
        if x==y:m[x]+=1
    return m
def measure(src,terminal=False):
    c=Counter();witness=None
    for w in src:
        c["words"]+=1
        k=len(w) if terminal and track(w) else (0 if terminal else boundary(w))
        if not k:continue
        u=w[:k];z=reads(u)
        assert z and track(u)
        c["boundaries"]+=1
        c["multiple_partitions"]+=sum(z.values())>1
        c["multiple_contents"]+=len(z)>1
        c["contiguous"]+=u[:k//2]==u[k//2:]
        if len(z)>1 and witness is None:
            witness=dict(raw=u,alternatives=[dict(w=k,n=v) for k,v in sorted(z.items())])
    return dict(counts=c,witness=witness)

def main():
    rng=Random(20261210);summary={}
    for n in (6,8,10):
        src=product(range(3),repeat=n) if n<10 else (tuple(rng.randrange(3) for _ in range(n)) for __ in range(1024))
        summary[f"first_ternary_{n}"]=measure(src)
    for n in (10,12):
        summary[f"first_binary_{n}"]=measure(product(range(2),repeat=n))
        summary[f"last_binary_{n}"]=measure(product(range(2),repeat=n),True)
    crafted=[]
    for _ in range(1024):
        root=tuple(rng.randrange(3) for _ in range(6))
        tags=[0]*6+[1]*6;rng.shuffle(tags);i=[0,0];word=[]
        for k in tags:
            word.append(root[i[k]]);i[k]+=1
        crafted.append(tuple(word))
    summary["first_ternary_crafted"]=measure(crafted)
    summary["last_ternary_crafted"]=measure(crafted,True)
    print(json.dumps(summary,indent=2,sort_keys=True))
if __name__=="__main__":main()
