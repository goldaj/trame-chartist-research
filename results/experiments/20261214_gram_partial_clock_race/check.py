from itertools import product,combinations_with_replacement
from collections import Counter
import json

intervals=list(combinations_with_replacement(range(5),2))
def sign(x):return (x>0)-(x<0)
def token(a,b,t):
 if t<max(a[1],b[1]): return None
 if a[1]<b[0]:return -1
 if b[1]<a[0]:return 1
 if a[0]==a[1]==b[0]==b[1]:return 0
 return "ambiguous"
c=Counter()
for a,b in product(intervals,repeat=2):
 valid={sign(x-y) for x in range(a[0],a[1]+1) for y in range(b[0],b[1]+1)}
 due=max(a[1],b[1])
 q=token(a,b,due)
 assert token(a,b,due-1) is None
 assert token(b,a,due)==(-q if isinstance(q,int) else q)
 assert q==(next(iter(valid)) if len(valid)==1 else 'ambiguous')
 c['pairs']+=1
 c['certified']+=q!='ambiguous'
 c['exact_equal']+=q==0
 c['midpoint_not_guaranteed']+=valid!={sign(sum(a)-sum(b))}
 c['earliest_not_guaranteed']+=valid!={sign(a[0]-b[0])}
 for a1,b1 in product(intervals,repeat=2):
  if not (a1[0]<=a[0]<=a[1]<=a1[1] and b1[0]<=b[0]<=b[1]<=b1[1]):continue
  q1=token(a1,b1,4)
  assert q1==q or q1=='ambiguous'
  c['expansion_checks']+=1
print(json.dumps(c))
