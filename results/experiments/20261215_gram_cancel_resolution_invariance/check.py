from itertools import product, permutations
from collections import defaultdict, Counter
import json

def loss(a,k):
    blocks=[a[i:i+k] for i in range(0,len(a),k)]
    d=sum(map(abs,a))-sum(abs(sum(b)) for b in blocks)
    assert d==2*sum(min(sum(max(x,0) for x in b),sum(max(-x,0) for x in b)) for b in blocks)
    return d

def key(a):return sum(a),sum(map(abs,a)),loss(a,3),loss(a,6)
def count(a):
    s=[x for x in a if x]
    return sum(x!=y for x,y in zip(s,s[1:]))
m=defaultdict(Counter)
w=defaultdict(dict)
n=0
for seq in product((-1,0,1),repeat=6):
    k=key(seq);r=count(seq)
    assert k[2]<=k[3]
    m[k][r]+=1;w[k][r]=seq
    for a,b in product(permutations(seq[:3]),permutations(seq[3:])):
        assert key(a+b)==k
        n+=1
A=[k for k in m if len(m[k])>1]
k=max(A,key=lambda v:max(m[v])-min(m[v]))
print(json.dumps(dict(words=3**6,checks=n,keys=len(m),ambiguous_keys=len(A),ambiguous_words=sum(sum(m[k].values()) for k in A),
    example=dict(key=k,choices=[(r,w[k][r]) for r in (min(m[k]),max(m[k]))])),indent=2))
