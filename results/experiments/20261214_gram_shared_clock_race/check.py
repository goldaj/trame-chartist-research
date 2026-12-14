from itertools import product
from collections import Counter
import json

sgn=lambda d:(d>0)-(d<0)
def true_rel(a,b,w):
 return {sgn((a+k+r)-(b+k+s)) for k in range(-2,3) for r,s in product(range(w+1),repeat=2)}
def marginal_rel(a,b,w):
 return {sgn(x-y) for x in range(a-2,a+3+w) for y in range(b-2,b+3+w)}
out={}
for w in range(3):
 res=Counter()
 for a,b in product(range(5),repeat=2):
  S=true_rel(a,b,w); T=marginal_rel(a,b,w)
  assert S<=T
  assert S=={sgn(a-b+r-s) for r,s in product(range(w+1),repeat=2)}
  res['shared_cert']+=len(S)==1
  res['marginal_cert']+=len(T)==1
  res['nominal_not_guaranteed']+=S!={sgn(a-b)}
  due=max(a,b)+2+w
  assert all(max(a+k+r,b+k+s)<=due for k in range(-2,3) for r,s in product(range(w+1),repeat=2))
  assert max(a+2+w,b+2+w)==due
  res['before_absolute_deadline_possible']+=max(a,b)<due
 out[w]=dict(res)
print(json.dumps(out))
