from collections import Counter
from itertools import product

def read(x, thresholds, drift=False):
    for i, (s,k) in enumerate(zip(x, thresholds), 1):
        if (s//2 if drift else s)<k:
            return i,False
    return 4,True

adaptive=(3,4,6); fixed=(3,3,3)
paths=list(product(range(12),repeat=3))
def joint(x):
    return tuple((v+6)%12 for v in x)
a=Counter(read(x,adaptive)[0] for x in paths)
f=Counter(read(x,fixed)[0] for x in paths)
s=Counter(read(x,adaptive,True)[0] for x in paths)
w=Counter(read(joint(x),adaptive)[0] for x in paths)
assert f=={1:432,2:324,3:243,4:729}
assert a==w=={i:432 for i in range(1,5)}
assert s=={1:864,2:576,3:288}
for x in paths:
    i,forced=read(x,adaptive)
    if not forced:
        for alt in product(range(12),repeat=3-i):
            assert read(x[:i]+alt,adaptive)==(i,False)
print(dict(sorted(f.items())),dict(sorted(a.items())),dict(sorted(s.items())))
print(sum(read(x,adaptive)!=read(joint(x),adaptive) for x in paths))
