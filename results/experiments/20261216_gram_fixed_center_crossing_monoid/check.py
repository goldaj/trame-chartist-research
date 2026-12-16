from itertools import product,combinations
from collections import Counter
import json

def summary(xs,cap=None):
 r=[x for x in xs if x]
 if not r:return (0,0,0)
 n=sum(a!=b for a,b in zip(r,r[1:]))
 return (r[0],r[-1],n if cap is None else min(n,cap))
def combine(a,b,cap=None):
 s,t,u=a;i,j,k=b
 if not s:return b
 if not i:return a
 n=u+k+(t!=i)
 return s,j,(n if cap is None else min(n,cap))
m=Counter(); counts=Counter()
for x in product((-1,0,1),repeat=8):
 a=summary(x);b=summary(x,3)
 counts[a[2]]+=1
 m["paths"]+=1
 m["saturated_exact_count_lost"]+=a[2]>3
 for k in range(1,8):
  for cap,d in ((None,a),(3,b)):
   assert combine(summary(x[:k],cap),summary(x[k:],cap),cap)==d
  m["cuts"]+=1
for x in product((-1,0,1),repeat=6):
 for i,j in combinations(range(1,6),2):
  for cap in (None,3):
   a,b,c=(summary(z,cap) for z in (x[:i],x[i:j],x[j:]))
   assert combine(a,combine(b,c,cap),cap)==combine(combine(a,b,cap),c,cap)==summary(x,cap)
  m["double_cuts"]+=1
assert summary((1,0,1))[2]==0 and summary((1,-1,1))[2]==2
print(json.dumps(dict(metrics=m,exact_count_hist=counts),indent=2))
