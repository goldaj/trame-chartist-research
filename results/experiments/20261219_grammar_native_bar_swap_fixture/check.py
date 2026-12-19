import itertools as it
import json
from collections import Counter

alphabet = tuple((*q, 1) for q in it.product((-1, 0, 1), (0, 1), (0, 1))) + ((0, 0, 0, 0),)
def build(forms):
    result = []
    o = 100
    for d, up, dn, v in forms:
        c = o + d
        result.append((o, max(o,c)+up, min(o,c)-dn, c, v))
        o = c
    return result

def witnesses(bars):
    o,h,l,c,v = zip(*bars)
    assert c[:-1] == o[1:]
    assert all(lo <= min(a,b) <= max(a,b) <= hi for a,hi,lo,b,_ in bars)
    return (c[0],max(c),min(c),c[-1]), (o[0],max(h),min(l),c[-1]), sum(v)
def rhythm(forms):
    s = ((d>0)-(d<0) for d,*_ in forms)
    return max((len(tuple(g)) for k,g in it.groupby(s) if k), default=0)

n = Counter()
ex = {}
for forms in it.product(alphabet, repeat=4):
    a0,b0,v0 = witnesses(build(forms))
    for j in range(3):
        if forms[j] == forms[j+1]:
            n["identical"] += 1
            continue
        moved = list(forms)
        moved[j],moved[j+1] = moved[j+1],moved[j]
        a1,b1,v1 = witnesses(build(moved))
        assert v0 == v1
        case = f"A{int(a0==a1)}B{int(b0==b1)}"
        n[case] += 1
        changed = rhythm(forms) != rhythm(moved)
        if changed:
            n["changed_" + case] += 1
        if b0==b1 and not (forms[j][-1] and forms[j+1][-1]):
            n["admitted_B_zero_volume"] += 1
        if case in ("A1B0", "A0B1") and case not in ex:
            ex[case] = [forms, moved[:], a0,a1,b0,b1]
        moved[j],moved[j+1] = moved[j+1],moved[j]
        assert tuple(moved) == forms and build(moved) == build(forms)
assert sum(n[k] for k in ("identical","A0B0","A0B1","A1B0","A1B1")) == 3*len(alphabet)**4
print(json.dumps(dict(counts=n, examples=ex),sort_keys=True))
