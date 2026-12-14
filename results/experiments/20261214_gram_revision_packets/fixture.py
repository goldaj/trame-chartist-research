from itertools import product

def tokens(old, revised, new, t):
    events = [(1, 'edition-1', old), (2, 'edition-2', (revised-old, new-revised))]
    return tuple(e for e in events if e[0] <= t)

rows=list(product(range(-1,2), repeat=3))
full=set()
net=set()
changed=masked=0
for old, revised, new in rows:
    a,b=tokens(old,revised,new,2)
    assert tokens(old,revised,new,1)==(a,)
    delta, growth = b[2]
    assert (a[2]+delta,a[2]+delta+growth)==(revised,new)
    assert len({e[1] for e in (b,b)})==1
    full.add((old,delta,growth))
    net.add((old,new-old))
    changed += old != revised
    masked += new == old and revised != old
print(len(rows), len(full), len(net), changed, masked)
