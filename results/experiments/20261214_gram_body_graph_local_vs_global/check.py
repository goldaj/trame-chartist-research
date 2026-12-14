from itertools import product,combinations
from collections import Counter
import json
I=list(combinations(range(5),2))
def overlap(a,b):return max(a[0],b[0])<min(a[1],b[1])
def parse(w):
 front=[0,0];parent=list(range(len(w)));rules=[]
 def root(x):
  while parent[x]!=x:x=parent[x]
  return x
 for k,z in enumerate(w):
  c=[i for i in range(k) if overlap(w[i],z)]
  L=k>=2 and not overlap(w[k-1],w[k-2]) and k-1 in c and k-2 in c
  R={root(i) for i in c};G=len(R)>=2
  if L and not front[0]:front[0]=k+1
  if G and not front[1]:front[1]=k+1
  rules.append((L,G))
  for j in R:parent[j]=k
 return tuple(front),rules
n=Counter();examples={}
for w in product(I,repeat=5):
 (a,b),rr=parse(w);n['words']+=1
 if a:assert parse(w[:a])[0][0]==a
 if b:assert parse(w[:b])[0][1]==b
 n['local']+=bool(a);n['global']+=bool(b)
 if a and not b:key='only_local'
 elif b and not a:key='only_global'
 elif a and b and a<b:key='local_first'
 elif a and b and b<a:key='global_first'
 elif a and b:key='same'
 else:key='neither'
 n[key]+=1
 if key not in ('same','neither'):examples.setdefault(key,(w,a,b))
 assert all(not(L!=G) for L,G in rr[:3])
print(json.dumps(dict(counts=n,examples=examples)))
