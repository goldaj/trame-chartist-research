from itertools import product
from collections import Counter
import json

c = Counter()
for m,a,s in product(range(-4,5),range(-4,5),range(-1,2)):
    b = m > 0
    z = m+a*s
    change = (z > 0) != b
    allowed = s != 0 and ((a > 0 and (s > 0) != b) or
                           (a < 0 and (s > 0) == b))
    p = m+a*s*int(change)
    assert (p > 0) == (z > 0)
    assert (m+a*s*int(allowed) > 0) == (z > 0)
    if a == 0 or s == 0:
        assert p == z == m
    c["cases"] += 1
    c["eligible_by_sign"] += allowed
    c["changes"] += change
    c["same_decision_different_logit"] += p != z
    c["zero_margin_changes"] += m == 0 and change
    c["exact_zero_exit"] += z == 0 and change
assert 1-2 <= 0 and 4-2 > 0
print(json.dumps(dict(c),sort_keys=True))
