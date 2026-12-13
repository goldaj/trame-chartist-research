from itertools import product
from collections import Counter, defaultdict
import json

# +1/+2 open, -1/-2 close. Unmatched closes as encountered,
# remaining opens bottom to top. None means internal mismatch.
def append(state, s):
    if state is None:
        return None
    c, o = state
    if s > 0:
        return c, o + (s,)
    if not o:
        return c + (-s,), o
    return (c, o[:-1]) if o[-1] == -s else None

def summarize(w):
    s = ((), ())
    for x in w:
        s = append(s, x)
    return s

def merge(a, b):
    if a is None or b is None:
        return None
    for t in b[0]:
        a = append(a, -t)
    return None if a is None else (a[0], a[1] + b[1])

def direct(w):
    stack = []
    for x in w:
        if x > 0:
            stack.append(x)
        elif not stack or stack.pop() != -x:
            return 'conflict'
    return 'incomplete' if stack else 'complete'

def verdict(s):
    if s is None or s[0]:
        return 'conflict'
    return 'incomplete' if s[1] else 'complete'

assert direct((1,2,-2,-1)) == 'complete'
assert direct((1,2,-1,-2)) == 'conflict'
alphabet = (1, 2, -1, -2)
p=q=0
buckets=defaultdict(Counter)
counts=Counter()
for w in product(alphabet, repeat=6):
    s=summarize(w)
    v=direct(w)
    assert verdict(s)==v==direct(tuple((1 if x>0 else -1)*(3-abs(x)) for x in w))
    counts[v]+=1
    for i in range(1,6):
        assert merge(summarize(w[:i]), summarize(w[i:]))==s
        p+=1
        for j in range(i+1,6):
            a,b,c=map(summarize,(w[:i],w[i:j],w[j:]))
            assert merge(merge(a,b),c)==merge(a,merge(b,c))==s
            q+=1
    k=tuple(w[i:i+2].count(x) for i in (0,2,4) for x in alphabet)
    buckets[k][v]+=1
m=[c for c in buckets.values() if len(c)>1]
print(json.dumps(dict(words=sum(counts.values()), classes=counts, two=p, three=q,
                      buckets=len(buckets), mixed=len(m),
                      words_in_mixed=sum(sum(c.values()) for c in m),
                      minimum_errors=sum(sum(c.values())-max(c.values()) for c in m)),sort_keys=True))
