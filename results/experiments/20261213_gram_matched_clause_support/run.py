from collections import Counter, defaultdict
from itertools import product
import json

def clause(a,b):
    start=next((i for i in range(len(a)) if a[i]!=b[i]),None)
    if start is None: return None,None
    stop=next((i for i in range(start+1,len(a)) if a[i]==b[i]),None)
    if stop is None: return start,None
    return start,(stop-start, int(a[stop]!=a[start]))

words=list(product((-1,1), repeat=4))
opened, fixed_mask, closed = Counter(), Counter(), 0
groups=[defaultdict(Counter) for _ in range(3)]
for a,b in product(words, repeat=2):
    s,out=clause(a,b)
    sr,_=clause(a,b[-1:]+b[:-1])
    opened['true']+=s is not None
    opened['rotated']+=sr is not None
    fixed_mask['same_opening_status']+=(s is None)==(sr is None)
    fixed_mask['same_start_including_absence']+=s==sr
    if out is None: continue
    closed+=1
    d,z=out
    k=(s,d)
    m=(a.count(1),b.count(1))
    for group,key in zip(groups,(k,k+m,k+m+(a[s],))):
        group[key][z]+=1
assert opened['true']==opened['rotated']
result=[]
for group in groups:
    result.append(dict(keys=len(group), exchangeable=sum(sum(c.values()) for c in group.values() if len(c)==2), disjoint_pairs=sum(min(c[0],c[1]) for c in group.values())))
assert all(result[i]['exchangeable']>=result[i+1]['exchangeable'] for i in range(2))
print(json.dumps(dict(couples=len(words)**2, opened=opened, aligned=fixed_mask, closed=closed, results=result), sort_keys=True))
