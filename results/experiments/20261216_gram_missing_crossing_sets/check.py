from itertools import product
from collections import Counter
import json

S=(-1,0,1)
def trans(xs,cap=None):
 Z={}
 for j in S:
  st={(j,0)}
  for x in xs:
   choices=S if x is None else (x,)
   nxt=set()
   for side,c in st:
    for u in choices:
     delta=(u!=0 and side!=0 and u!=side)
     k=c+delta
     nxt.add((u or side,k if cap is None else min(k,cap)))
   st=nxt
  Z[j]=st
 return Z
def merge(a,b,cap=3):
 return {j:{(v,min(n+m,cap)) for u,n in a[j] for v,m in b[u]} for j in S}
def score(x):
 z=[a for a in x if a];return sum(a!=b for a,b in zip(z,z[1:]))
m=Counter(); ex=None
for x in product((*S,None),repeat=7):
 exact={score(y) for y in product(*(S if a is None else (a,) for a in x))}
 r={n for j,n in trans(x)[0]}
 q={n for j,n in trans(x,3)[0]}
 assert r==exact and q=={min(n,3) for n in exact}
 for k in range(1,len(x)):
  assert merge(trans(x[:k],3),trans(x[k:],3))==trans(x,3)
  m["cuts"]+=1
 if None not in x:continue
 m["incomplete"]+=1
 if len(r)!=max(r)-min(r)+1:
  m["holes"]+=1
  if ex is None:ex=dict(sequence=x,possible_counts=sorted(r))
 if q=={3}:m["necessary"]+=1
 elif 3 not in q:m["impossible"]+=1
 else:
  m["undetermined"]+=1
  bad=score([a or 0 for a in x])>=3
  m["naive_up"]+=bad
  m["naive_down"]+=not bad
assert ex
print(json.dumps(dict(metrics=m,example=ex),indent=2))
