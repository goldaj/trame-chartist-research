from itertools import product,accumulate
from collections import Counter
import json
sgn=lambda x:(x>0)-(x<0)
def path(w):
 z=list(accumulate(w));prev=None
 for k in range(3,len(w)+1):
  u=[k*z[i]-(i+1)*z[k-1] for i in range(k-1)]
  a,b=u.index(max(u)),u.index(min(u))
  if prev is not None:
   rc=(b<prev[1])-(a<prev[0]);s=sgn(z[k-2]-(k-1)*w[k-1])
   assert not (a<prev[0] and b<prev[1])
   if rc:assert rc==s
   yield k,rc,s
  prev=a,b
n=Counter();examples={}
for w in product((-2,-1,1,2),repeat=8):
 a=list(path(w));b=list(path(tuple(-x for x in w)));n['words']+=1
 assert a==[(k,-c,-s) for k,c,s in b]
 K=next((k for k,c,s in a if c),0);L=next((k for k,c,s in a if s),0)
 n['first_geometric']+=bool(K);n['first_scalar']+=bool(L)
 n['same_emit']+=bool(K and K==L);n['scalar_only']+=bool(L and not K);n['scalar_earlier']+=bool(K and L<K)
 assert not K or 0<L<=K
 if L and not K:examples.setdefault('scalar_only',w)
 if K:
  assert (K,a[K-4][1],a[K-4][2])==next((z for z in path(w[:K]) if z[1]),None)
 for k,c,t in a:
  n['comparisons']+=1;n['slope_change']+=bool(t);n['geometric']+=bool(c);n['slope_change_no_rewind']+=bool(t and not c)
print(json.dumps(dict(counts=n,examples=examples)))
