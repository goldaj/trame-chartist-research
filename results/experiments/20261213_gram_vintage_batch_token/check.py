from itertools import permutations
from collections import Counter
from dataclasses import dataclass

@dataclass(frozen=True)
class Token:
    available: int
    period: int
    first: int
    current: int
    first_delta: int | None
    edition_delta: int | None
    revisions: tuple

def ingest(editions):
    first={}; current={};prev=-1; output=[]
    for stamp,rows in editions:
        if stamp<=prev:raise ValueError("non-increasing edition availability")
        batch={}
        for p,v in rows:
            if p in batch and batch[p]!=v:raise ValueError("conflicting duplicate")
            batch[p]=v
        if not batch:raise ValueError("empty edition")
        rev=tuple((p,v-current[p]) for p,v in sorted(batch.items()) if p in current and v!=current[p])
        for p,v in batch.items():
            first.setdefault(p,v)
        current.update(batch); top=max(current); past=top-1
        d0=first[top]-first[past] if past in first else None
        d1=current[top]-current[past] if past in current else None
        if past in current:assert d1==d0+(current[top]-first[top])-(current[past]-first[past])
        output.append(Token(stamp,top,first[top],current[top],d0,d1,rev));prev=stamp
    return tuple(output)

head=[(9,[(1,100)]),(15,[(2,110)])]
rows=[(3,115),(1,98),(2,120)]
later=[(25,[(1,88)]),(26,[(3,116)]),(28,[(5,122)])]
X=ingest(head+[(20,rows)])
for w in permutations(rows):
    assert ingest(head+[(20,w)])==X
    assert ingest(head+[(20,w)]+later)[:len(X)]==X
for t,r in [(8,rows),(20,[(1,98),(1,88)])]:
    try: ingest(head+[(t,r)])
    except ValueError:pass
    else: raise AssertionError
y=ingest(head+[(20,rows)]+later)
assert (X[-1].first_delta,X[-1].edition_delta)==(5,-5)
assert y[3].current==115 and y[4].current==116 and y[4].first==115
assert y[-1].first_delta is None
naive=Counter(r[-1][0] for r in permutations(rows))
print(X[-1],len(naive),sum(count for p,count in naive.items() if p!=3),y[-1])
