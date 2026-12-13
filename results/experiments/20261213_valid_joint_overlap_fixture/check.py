from itertools import combinations
from collections import Counter
from math import sqrt

U = set(range(8))
E = set(range(4))
subsets = lambda n: list(map(set, combinations(sorted(U), n)))
def report(xs):
    n = sum(xs.values())
    m = sum(k*v for k,v in xs.items())/n
    s = sqrt(sum((k-m)**2*v for k,v in xs.items())/n)
    return (n,round(m,6),round(s,6),dict(sorted(xs.items())))
for k in (4,6,8):
    count=Counter(len(s&E) for s in subsets(k))
    assert report(count)[1]==k/2
    print(k,report(count))
ss=subsets(4)
ind=Counter(len((x|y)&E) for x in ss for y in ss)
assert report(ind)[1]==3
print('independent',report(ind))
