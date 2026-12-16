from itertools import product,accumulate
from collections import Counter
import json

def stack(items):
 out=[]
 for i,s in items:
  if not s:continue
  if out and out[-1][1]!=s:out.pop()
  else:out.append((i,s))
 return tuple(out)

N=8
stats=Counter()
for x in product((-1,0,1),repeat=N):
 src=tuple(enumerate(x))
 full=stack(src)
 for j in range(1,N):
  a,b=src[:j],src[j:]
  u,v=stack(a),stack(b)
  L,R=stack(u+b),stack(a+v)
  assert L==full
  assert [s for _,s in R]==[s for _,s in full]
  K=len(u); side=u[0][1] if u else 0
  retreat=-min(accumulate((0,)+tuple(s*side for _,s in b)))
  n=K-min(K,retreat)
  assert tuple(q for q in full if q[0]<j)==u[:n]
  stats["comparisons"]+=1
  stats["left_loss"]+=L!=full
  stats["right_loss"]+=R!=full
  stats["old_survivors_predicted"]+=n
  stats["prefix_stacks_emptied"]+=K>0 and n==0
p=((0,1),)
b1=((1,-1),(2,1))
b2=((1,1),(2,-1))
assert stack(b1)==stack(b2)==()
assert stack(p+b1)==((2,1),)
assert stack(p+b2)==p
print(json.dumps(dict(metrics=stats,example=dict(prefix=p,suffix1=b1,suffix2=b2,
 left_after_suffix1=stack(p+b1),left_after_suffix2=stack(p+b2))),indent=2))
