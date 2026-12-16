from collections import deque
from fractions import Fraction as F
from itertools import product
import json

HALF = F(1, 2)

def run(prehistory, post, w=1, mode="fixed"):
    if mode == "fixed":
        state = deque((F(y)-HALF for y in prehistory), maxlen=w)
    elif mode == "own":
        state = deque((F(y)-HALF for y in prehistory), maxlen=w)
    else:
        state = deque((F(y) for y in prehistory), maxlen=w)
    result = []
    for y in post:
        if mode == "binary":
            p = F(state[-1] >= 0)
        else:
            p = HALF + sum(state)/(2*len(state))
        result.append(p)
        state.append(F(y) - (HALF if mode == "fixed" else p))
    return result, tuple(state)

n = 12
post = (0,)*n
data = {}
for mode in ("fixed", "own", "binary"):
    a, _ = run((0,), post, mode=mode)
    b, _ = run((1,), post, mode=mode)
    c, _ = run((0,), post, mode=mode)
    assert a == c
    gaps = [y-x for x,y in zip(a,b)]
    data[mode] = {"unequal_forecasts": sum(x!=0 for x in gaps),
                  "first_gap": str(gaps[0]), "last_gap": str(gaps[-1])}
    if mode == "fixed":
        assert gaps[0] == HALF and gaps[1:] == [0]*(n-1)
    if mode == "own":
        assert all(g == HALF*(-HALF)**i for i,g in enumerate(gaps))
    if mode == "binary":
        # At time zero both have nonnegative residuals, so this fixture
        # coalesces immediately. Start the opposite history on label 0
        # with a valid budget-one prediction p=1 (residual -1).
        assert all(g == 0 for g in gaps)
# Compare two *reachable* states from a common binary policy:
# common current prediction 1 (last residual 0), then true answer 0 or 1.
a, b = deque([-1], maxlen=1), deque([0], maxlen=1)
gaps = []
for y in post:
    p, q = int(a[-1]>=0), int(b[-1]>=0)
    gaps.append(q-p)
    a.append(y-p)
    b.append(y-q)
assert gaps == [(-1)**i for i in range(n)]
data["binary_reachable"] = {"unequal_forecasts": n, "first_gap": gaps[0], "last_gap": gaps[-1]}
checks = 0
for w in (1,2,3,5):
    for suffix in product((0,1), repeat=w):
        a, sa = run((0,)*w, suffix, w)
        b, sb = run((1,)*w, suffix, w)
        assert sa == sb and sa == tuple(F(y)-HALF for y in suffix)
        assert run((0,)*w, suffix+(0,), w)[0][-1] == run((1,)*w, suffix+(0,), w)[0][-1]
        checks += 1
data["fixed_suffixes_verified"] = checks
print(json.dumps(data, indent=2))
