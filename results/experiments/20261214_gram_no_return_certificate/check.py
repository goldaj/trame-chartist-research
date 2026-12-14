from itertools import product
from collections import Counter
import json
A=(-2,-1,1,2)
K=(4,6,8)
Modes=('pile','file','contenu')
def possible(w,k,mode):
 if len(w)<=k//2:return True
 a=tuple(-x for x in w[:k//2]);b=w[k//2:min(k,len(w))]
 if mode=='pile': return a[::-1][:len(b)]==b
 if mode=='file': return a[:len(b)]==b
 return not (Counter(b)-Counter(a))
def closes(w,mode):
 return any(len(w)>=k and possible(w,k,mode) for k in K)
out={}
for mode in Modes:
 continuable=[set() for _ in range(9)]
 successful=set()
 words=list(product(A,repeat=8))
 for w in words:
  if closes(w,mode):
   successful.add(w)
   for j in range(9):continuable[j].add(w[:j])
 cert={}
 for j in range(9):
  for p in product(A,repeat=j):
   direct=any(possible(p,k,mode) for k in K)
   assert direct==(p in continuable[j])
   cert[p]=not direct
 hist=Counter()
 for w in words:
  d=next((j for j in range(9) if cert[w[:j]]),None)
  assert (w in successful)==(d is None)
  if d is not None:hist[d]+=1
 out[mode]=dict(success=len(successful),no_close=len(words)-len(successful),failure_by_first_step=dict(sorted(hist.items())),
   early=sum(x for j,x in hist.items() if j<8),
   example_first_early=next(w[:5] for w in words if cert[w[:5]]) )
print(json.dumps(out))
