from itertools import product,combinations
from collections import defaultdict
import json
def run(seq,n=0):
    out=[]
    for i,x in enumerate(seq,1):
        for _ in range(x):
            n=(n+1)%3
            if n==0:out.append(i)
    return n,tuple(out)
def build(seq): return len(seq),tuple(run(seq,n) for n in range(3))
def join(a,b):
    na,sa=a;nb,sb=b
    return na+nb,tuple((sb[k][0],z+tuple(na+q for q in sb[k][1])) for k,z in sa)
assert run([1,0,1,1])==(0,(4,))
assert run([2,0,1,1])==(1,(3,))
m=defaultdict(set);diff=dur=checked=0
for a in product(range(2),repeat=6):
 for b in product(range(2),repeat=6):
    seq=[x|y for x,y in zip(a,b)]
    n,fs=run(seq); naive=run([x+y for x,y in zip(a,b)])[1]
    diff+=fs!=naive;dur+=fs!=(3,6)
    m[sum(a),sum(b)].add(fs)
    for i,j in combinations(range(1,6),2):
        x,z,w=map(build,[seq[:i],seq[i:j],seq[j:]])
        assert join(join(x,z),w)==join(x,join(z,w))==build(seq)
        checked+=3
    for i in range(7):
        assert tuple(q for q in fs if q<=i)==run(seq[:i])[1]
print(json.dumps(dict(pairs=4096, incoming_state_checks=checked, distinct_from_sum=diff, distinct_from_fixed=dur, ambiguous_marginals=sum(len(x)>1 for x in m.values()), marginal_pairs=len(m), maximum_outcomes=max(map(len,m.values()))),indent=2))
