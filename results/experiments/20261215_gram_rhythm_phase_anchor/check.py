from itertools import product,accumulate
from collections import Counter,defaultdict
import json
N=8
def hit(w):
    return next((1 if q>=2 else -1 for q in accumulate(w) if abs(q)>=2),0)
words=list(product((-1,0,1),repeat=N))
A={k:defaultdict(set) for k in ('bare','first','last','ends','index','bag_ends')}
count={k:Counter() for k in A}
marks={}
for w in words:
    k=min(range(N),key=lambda j:w[j:]+w[:j]);r=w[k:]+w[:k]
    assert r[-k:]+r[:-k]==w
    H=hit(w)
    pairs=dict(bare=r,first=(r,w[0]),last=(r,w[-1]),ends=(r,w[0],w[-1]),index=(r,k),
        bag_ends=(tuple(w.count(t) for t in (-1,0,1)),w[0],w[-1]))
    for n,z in pairs.items():
        count[n][z]+=1;A[n][z].add(H)
    marks.setdefault(r,{}).setdefault(H,w)
assert any(len(x)>1 for x in marks.values())
a=(1,1,-1,-1,0,0,0,0);b=(-1,-1,0,0,0,0,1,1)
assert a[2:]+a[:2]==b and hit(a)==1 and hit(b)==-1
o={}
for n,v in A.items():
    c=count[n]
    o[n]=dict(vocab=len(c),target_cert=int(sum(c[k] for k,h in v.items() if len(h)==1)),
        sequence_cert=int(sum(x==1 for x in c.values())),maximum_collision=max(c.values()),
        target_collision_count=int(sum(len(h)>1 for h in v.values())))
assert o['index']['target_cert']==o['index']['sequence_cert']==len(words)
print(json.dumps(dict(words=len(words),result=o),indent=2))
