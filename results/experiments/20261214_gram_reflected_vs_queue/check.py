from itertools import product
from collections import Counter
import json

def parse(w):
 out=[0,0,0]
 for k in (4,6,8):
  if k>len(w):break
  a=tuple(-x for x in w[:k//2]);b=w[k//2:k]
  for i,q in enumerate((a[::-1]==b,a==b,sorted(a)==sorted(b))):
   if q and not out[i]:out[i]=k
 return tuple(out)

c=Counter();examples={}
for w in product((-2,-1,1,2),repeat=8):
 a,b,u=parse(w)
 for i,k in enumerate((a,b,u)):
  if k:assert parse(w[:k])[i]==k
 assert not a or 0<u<=a
 assert not b or 0<u<=b
 c['n']+=1
 c['stack']+=bool(a);c['queue']+=bool(b);c['multiset']+=bool(u)
 c['only_stack']+=bool(a and not b);c['only_queue']+=bool(b and not a)
 c['both_same']+=bool(a and a==b);c['both_different']+=bool(a and b and a!=b)
 c['only_multiset']+=bool(u and not a and not b)
 if a and not b:examples.setdefault('stack',w)
 if b and not a:examples.setdefault('queue',w)
 if a and b and a!=b:examples.setdefault('different',w)
print(json.dumps(dict(counts=c,examples=examples)))
