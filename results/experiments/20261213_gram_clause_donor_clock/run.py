from collections import Counter, defaultdict
from itertools import product
import json

def clause(a,b):
    start=next((i for i in range(len(a)) if a[i]!=b[i]),None)
    if start is None: return None,None
    stop=next((i for i in range(start+1,len(a)) if a[i]==b[i]),None)
    if stop is None: return start,None
    return start,(stop-start, int(a[stop]!=a[start]))

from random import Random
from statistics import median
words=list(product((-1,1), repeat=4))
pool=[]
for a,b in product(words, repeat=2):
    s,out=clause(a,b)
    if out is not None:
        d,y=out
        pool.append(((s,d,a.count(1),b.count(1),a[s]),y))
assert len(pool)==176

def witness(seq):
    last={}
    for k,y in seq:
        yield last.get(k)
        last[k]=y

rows=[]
for j in range(12):
    seq=pool.copy()
    Random(2026121300+j).shuffle(seq)
    d=list(witness(seq))
    half=len(seq)//2
    mutated=seq[:half]+[(k,1-y) for k,y in seq[half:]]
    assert list(witness(mutated))[:half+1]==d[:half+1]
    h=defaultdict(set)
    possible=0
    for k,y in seq:
        possible+=1-y in h[k]
        h[k].add(y)
    rows.append((sum(len(h[k])==2 for k,y in seq),sum(x is not None for x in d),possible,sum(x is not None and x!=y for x,(k,y) in zip(d,seq))))
print(json.dumps(dict(n=len(pool), summaries=[dict(min=min(v), median=median(v), max=max(v)) for v in zip(*rows)], keys=['retrospective_opposite','past_any','past_opposite','naive_flip'], by_seed=rows),sort_keys=True))
