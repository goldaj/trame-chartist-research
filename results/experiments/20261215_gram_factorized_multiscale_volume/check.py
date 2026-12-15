from itertools import product
from collections import Counter
import math,json
def runs(w):
    signed=0;age=0;last=0;out=[]
    for i,x in enumerate(w):
        if age and x!=signed:
            last=signed;out.append((i,last,age));age=0
        signed=x;age+=1
        if age==4:
            last=signed;out.append((i,last,age));age=0
    return (last,age),out
def H(c):
    n=sum(c.values())
    return -sum((k/n)*math.log2(k/n) for k in c.values())
A=Counter();B=Counter()
for w in product((-1,1),repeat=14):
    event,closed=runs(w)
    for k in (3,7,10):
        assert [x for x in closed if x[0]<k]==runs(w[:k])[1]
    a=sum(w[-2:]);b=sum(w[-6:]);c=sum(w[-6:-4])
    A[(a,b,event)]+=1;B[(c,b,event)]+=1
def summarize(c):
    z=[Counter() for _ in range(3)];ab=Counter()
    for (a,b,e),n in c.items():
        z[0][a]+=n;z[1][b]+=n;z[2][e]+=n;ab[a,b]+=n
    size=[len(q) for q in z];h=[H(q) for q in z];joint=H(c);pair=H(ab)
    pairs=[(a,b) for a,b in product(z[0],z[1]) if (a,b) not in ab]
    absent=[(a,b,e) for a,b,e in product(*z) if (a,b,e) not in c]
    witness=[(a,b,e) for a,b,e in absent if (a,b) in ab]
    return dict(words=sum(c.values()),sizes=size,product=math.prod(size),reachable=len(c),
                fixed_bits=[math.ceil(math.log2(x)) for x in [math.prod(size),len(c)]],marginal_entropies=h,
                independent_entropy=sum(h),joint_entropy=joint,saved_vs_independent=sum(h)-joint,
                chain=[h[0],pair-h[0],joint-pair],absent_pair_count=len(pairs),absent_pair_example=pairs[0],
                absent_with_pair_count=len(witness),absent_with_pair_example=witness[0] if witness else None)
R={k:summarize(z) for k,z in [('aligned',A),('earlier_inside_same_window',B)]}
print(json.dumps(R,indent=2))
