from itertools import product,accumulate
from collections import Counter
import json
sign=lambda x:(x>0)-(x<0)
def close(w,rule):
 u=v=0
 for i,x in enumerate(w,1):
  u+=abs(x)==1;v+=abs(x)==2
  if i<2:continue
  if rule=='binary':
   if u+v>=4:return i
   continue
  if u+2*v<4:continue
  if {'legacy':u%2==v%2,'even':(u+v)%2==0,'strict':u%2==v%2==0}[rule]:return i
def sd(w,i):return sign(sum(accumulate(w[:i])))
C=Counter();groups={}
for w in product(range(-2,3),repeat=6):
 a=close(w,'legacy');assert a==close(w,'even')
 b,c=close(w,'strict'),close(w,'binary')
 C['total']+=1
 for k,i in [('strict',b),('binary',c)]:
  C[k+'_changed']+=i!=a;C[k+'_emit']+=i is not None
  if i is not None and a is not None:C[k+'_inversions']+=sd(w,i)*sd(w,a)<0
 if b is not None:
  assert b==close(w[:b],'strict')==close(w[:b]+(2,)*(6-b),'strict')
  assert b==close(tuple(-x for x in w),'strict')
 key=(tuple(map(sign,w)),sum(map(abs,w)),a)
 groups.setdefault(key,set()).add(b)
C['groups']=len(groups);C['order_collision_groups']=sum(len(s)>1 for s in groups.values())
demo=[(2,1,2,1,1,2),(2,1,1,1,2,2)]
C['fixture_a']=[close(demo[0],x) for x in ('legacy','strict','binary')]
C['fixture_b']=[close(demo[1],x) for x in ('legacy','strict','binary')]
print(json.dumps(C))
