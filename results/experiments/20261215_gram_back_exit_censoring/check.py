from itertools import product
from collections import defaultdict, Counter
import json

bags=defaultdict(Counter)
seen={};forced=Counter();eq_hit=0
for w in product(range(5),repeat=6):
    lo,hi,c=min(w),max(w),w[-1]
    R=hi-lo
    upper=next((k for k,x in enumerate(reversed(w[:-1]),1) if 4*(x-c)>R),6)
    lower=next((k for k,x in enumerate(reversed(w[:-1]),1) if 4*(c-x)>R),6)
    U=4*(hi-c)>R;D=4*(c-lo)>R
    assert (upper<6,lower<6)==(U,D)
    assert (U or D)==(R>0)
    if R and (4*(hi-c)==R or 4*(c-lo)==R):eq_hit+=1
    forced[int(U)+int(D)]+=1
    z=(lo,hi,c);k=(upper,lower)
    bags[z][k]+=1;seen[z,k]=w
cand=[z for z,b in bags.items() if len(b)>1]
z=(0,4,2)
assert z in cand
a=sorted(bags[z])
print(json.dumps(dict(words=5**6,keys=len(bags),ambiguous_age_keys=len(cand),ambiguous_age_words=sum(sum(bags[z].values()) for z in cand),touch_count=forced,equality_words=eq_hit,examples=[(k,seen[z,k]) for k in (a[0],a[-1])]),indent=2))
