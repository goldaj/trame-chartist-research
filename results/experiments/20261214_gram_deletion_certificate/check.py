from itertools import product
from collections import Counter, defaultdict
A=(-1,0,1)
def sign(x): return (x>0)-(x<0)
def hit(xs,k=2):
    s=0
    for i,x in enumerate(xs,1):
        s+=x
        if abs(s)==k: return i,sign(s)
    return 0,0
def cert(xs):
    for i in range(1,len(xs)+1):
        p=xs[:i]
        _,d=hit(p)
        if d and all(hit(p[:j]+p[j+1:])[1]==d for j in range(i) if p[j]):
            return i,d
    return 0,0
c=Counter(); g=defaultdict(set); changes=Counter(); witness={}
for x in product(A,repeat=8):
    t,d=cert(x)
    tp,dp=cert(x[1::-1]+x[2:])
    changes['closure_or_sign']+=(t,d)!=(tp,dp)
    changes['same_closed_time_opposite_sign']+=bool(t and tp==t and d!=dp)
    changes['different_time']+=t!=tp
    t3,d3=hit(x,3)
    expected=(t3,d3) if t3 and all(hit(x[:j]+x[j+1:t3])[1]==d3 for j in range(t3) if x[j]) else (0,0)
    assert (t,d)==expected
    c['threshold3_closed']+=bool(t3)
    if not t: continue
    c['closed']+=1
    c['raw_delay']+=t-hit(x)[0]
    net=sign(sum(x[:t]))
    if net!=d:
        c['net_diff']+=1
        witness.setdefault('net_difference',(x[:t],d,net))
    c['net_opposite']+=net==-d
    key=(t,x[:t].count(-1),x[:t].count(1))
    g[key].add(d)
    for a in A:
        assert cert(x+(a,))==(t,d)
        c['append_checks']+=1
    if t and tp==t and d!=dp:
        witness.setdefault('same_time_swap',(x[:t],d,dp))
print(dict(c),dict(changes),sum(len(s)>1 for s in g.values()),len(g),witness)
