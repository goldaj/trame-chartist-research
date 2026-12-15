from itertools import product,combinations
from collections import Counter
import json
I=list(combinations(range(5),2))
def overlap(a,b):return max(a[0],b[0])<min(a[1],b[1])
def gap(a,b):return min(a[1],b[1])<max(a[0],b[0])
def parse(w):
 front=[0]*4;P=list(range(len(w)));env=list(w)
 def root(j):
  while P[j]!=j:j=P[j]
  return j
 for k,z in enumerate(w):
  c=[i for i in range(k) if overlap(w[i],z)]
  L=k>=2 and not overlap(w[k-1],w[k-2]) and k-1 in c and k-2 in c
  R={root(i) for i in c};G=len(R)>=2
  bits=(L,L and gap(w[k-1],w[k-2]),G,G and any(gap(env[i],env[j]) for i,j in combinations(R,2)))
  for v,q in enumerate(bits):
   if q and not front[v]:front[v]=k+1
  if R:env[k]=(min([z[0],*[env[i][0] for i in R]]),max([z[1],*[env[i][1] for i in R]]))
  for j in R:P[j]=k
 return tuple(front)
c=Counter();ex={}
for w in product(I,repeat=5):
 a,b,d,e=parse(w)
 for i,k in enumerate((a,b,d,e)):
  if k:assert parse(w[:k])[i]==k
 assert not b or 0<a<=b
 assert not e or 0<d<=e
 c['n']+=1
 for k,f in zip(('local_touch','local_gap','global_touch','global_gap'),(a,b,d,e)):c[k]+=bool(f)
 c['memory_touch_diff']+=a!=d;c['memory_gap_diff']+=b!=e
 c['gap_local_diff']+=a!=b;c['gap_global_diff']+=d!=e
 c['mixed_diff']+=b!=d
 if b!=e:ex.setdefault('memory_fixed_gap',(w,(a,b,d,e)))
 if a!=b:ex.setdefault('gap_fixed_local',(w,(a,b,d,e)))
assert c['local_touch']==25524 and c['global_touch']==26598
print(json.dumps(dict(counts=c,examples=ex)))
