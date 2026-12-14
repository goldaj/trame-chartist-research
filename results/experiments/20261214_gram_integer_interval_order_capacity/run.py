from itertools import product, permutations
from collections import Counter
import json
I=[(a,b) for a in range(5) for b in range(a,5)]
P=list(permutations(range(4)))
def greedy(box,perm):
 v=-1
 for j in perm:
  l,h=box[j]
  v=max(v+1,l)
  if v>h:return False
 return True
def pairwise(box,perm):
 return all(box[i][0]<box[j][1] for n,i in enumerate(perm) for j in perm[n+1:])
def top(box):
 return {j for j in range(4) if box[j][1]>max(box[i][0] for i in range(4) if i!=j)}
def audit():
 C=Counter()
 for box in product(I,repeat=4):
  O=set();T=set()
  for v in product(*(range(a,b+1) for a,b in box)):
   x=max(v)
   if v.count(x)==1:T.add(v.index(x))
   if len(set(v))==4:O.add(tuple(sorted(range(4),key=v.__getitem__)))
  G={p for p in P if greedy(box,p)}
  H={p for p in P if pairwise(box,p)}
  assert G==O and T==top(box) and G<=H
  C['panels']+=1
  C['has_strict']+=bool(G)
  C['has_pairwise_extra']+=bool(H-G)
  C['feasible_permutations']+=len(G);C['spurious_permutations']+=len(H-G)
  C['can_have_unique_top_but_no_strict_order']+=bool(T) and not G
 f=((0,1),)*4
 assert all(pairwise(f,p) and not greedy(f,p) for p in P)
 assert len(top(f))==4
 return C
if __name__=="__main__":
 print(json.dumps(audit(),indent=2))
