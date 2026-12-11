from itertools import product, permutations
from collections import Counter
from itertools import accumulate

c=Counter()
p=list(permutations(range(6)))
for w in product((0,2),repeat=6):
    good=[]
    for o in p:
        t=0
        for i in o:
            t=max(t,i)
            if t>i+w[i]: break
        else:
            good.append(o)
    for s in product((-1,1),repeat=6):
        if sum(s): continue
        minima=[min(accumulate(s[i] for i in o)) for o in good]
        robust=min(minima)>=0
        fragile=not robust and max(minima)>=0
        state='robust' if robust else 'fragile' if fragile else 'invalid'
        c[(min(accumulate(s))>=0,state)]+=1
assert c=={(True,'robust'):128,(True,'fragile'):192,(False,'fragile'):328,(False,'invalid'):632}
print(c)
