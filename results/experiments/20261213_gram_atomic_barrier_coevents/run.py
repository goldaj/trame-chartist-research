from collections import Counter
from itertools import product
def run(rows, order=None):
    total=0
    for i,(a,b) in enumerate(rows,1):
        for x in (a+b,) if order is None else ((b,a) if order[i-1] else (a,b)):
            total+=x
            if abs(total)>=2:
                return i, 1 if total>0 else -1
    return None
out=Counter()
orders=list(product((0,1),repeat=3))
for word in product((-1,0,1),repeat=6):
    rows=list(zip(word[::2],word[1::2]))
    a=run(rows); b=run(rows,(0,0,0)); c=run(rows,(1,1,1))
    vals={run(rows,o) for o in orders}
    assert a in vals
    assert a==run([(y,x) for x,y in rows])
    assert run([(-x,-y) for x,y in rows])==(None if a is None else (a[0],-a[1]))
    if a is not None:
        assert run(rows[:a[0]])==a
    out.update(total=1,atomic_emits=a is not None,source_order_changed=b!=c,
        ambiguous=len(vals)>1,fixed_vs_atomic=b!=a,phantom_any=a is None and len(vals)>1,
        phantom_fixed=a is None and b is not None,early_any=a is not None and any(x and x[0]<a[0] for x in vals),
        opposite_any=a is not None and any(x and x[1]!=a[1] for x in vals))
print(dict(out))
