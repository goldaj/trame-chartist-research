from itertools import product
from collections import Counter
import json

# A+/A- open a typed credit; B+/B- spend one matching live credit.
# 0 is an observed step without an event, not an unknown future value.
def parse(seq, ttl, last):
    q = {1: [], -1: []}
    out = []
    for t, e in enumerate(seq):
        for k in q:
            q[k] = [s for s in q[k] if t-s <= ttl]
        if e in (1, -1):
            q[e].append(t)
            out.append(None)
        elif e in (2, -2) and q[e//2]:
            s=q[e//2].pop(-1 if last else 0)
            out.append((s, t, e//2))
        else:
            out.append(None)
    return tuple(out)

def run():
    c=Counter()
    for seq in product((0,1,-1,2,-2), repeat=7):
        a,b = parse(seq,3,False),parse(seq,3,True)
        am,bm = (tuple(x is not None for x in z) for z in (a,b))
        c['paths']+=1
        c['different_pairs'] += a != b
        c['different_clocks'] += am != bm
        c['equal_clock_distinct_pairs'] += am == bm and a != b
        for t in (3,5):
            assert parse(seq[:t],3,False)==a[:t]
            assert parse(seq[:t],3,True)==b[:t]
        x,y = parse(seq,99,False),parse(seq,99,True)
        assert tuple(u is not None for u in x)==tuple(v is not None for v in y)
    return c

if __name__ == "__main__":
    print(json.dumps(run(),sort_keys=True))
