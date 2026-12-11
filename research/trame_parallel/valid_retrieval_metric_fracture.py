from itertools import product
from collections import Counter

pairs=Counter((abs(x-a),abs(x-b)) for x,a,b in product(range(4),repeat=3))
n=0
c=Counter()
for word in product(pairs,repeat=3):
    left,right=zip(*word)
    d=[x-y for x,y in word]
    v=[(x-y)*(x+y) for x,y in word]
    if sum(d)*sum(v)>=0: continue
    w=pairs[word[0]]*pairs[word[1]]*pairs[word[2]]
    n+=w
    if sum(d[:2])*sum(v[:2])<=0: continue
    key='|'.join(sorted(''.join(map(str,sorted(x))) for x in (left,right)))
    c[key]+=w
assert n==5904 and sum(c.values())==3152 and dict(c)=={"003|022":448,"002|111":432,"003|112":528,"013|122":1312,"023|222":256,"033|223":176}
print(n,dict(c))
