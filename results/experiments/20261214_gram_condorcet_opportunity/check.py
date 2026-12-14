from itertools import product, permutations
from collections import Counter
import json
P=list(permutations(range(4)))
F=((0,1,2),(1,2,3),(0,1,3),(0,2,3))
def signs(rank,triplet):
 a,b,c=triplet
 e=[1 if sum(r[x]>r[y] for r in rank)>=2 else -1 for x,y in [(a,b),(b,c),(c,a)]]
 return e[0] if e[0]==e[1]==e[2] else 0
c=Counter();examples={}
for ranks in product(P,repeat=3):
 x,y,z,t=[signs(ranks,f) for f in F]
 if len(set(ranks))<3:
  c['duplicated_orders']+=1
  assert not any((x,y,z,t))
 c['n']+=1
 if x:
  c['early_shared']+=1
  continue
 c['eligible4']+=1
 c['at4_contiguous']+=bool(y);c['at4_bridge']+=bool(z);c['at4_other']+=bool(t)
 yzt=[k for k in (y,z,t) if k]
 c['at4_any']+=bool(yzt)
 if yzt:
  c[f'multiplicity_{len(yzt)}']+=1
  c['opposite_signs']+=len(set(yzt))>1
 if not y and z:examples.setdefault('bridge_not_contiguous',ranks)
 if yzt and len(set(yzt))>1:examples.setdefault('opposite',ranks)
assert c['n']==24**3
assert c['at4_contiguous']==c['at4_bridge']==c['at4_other']
print(json.dumps(dict(counts=c,examples=examples)))
