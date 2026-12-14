from itertools import product
from collections import Counter
import json
A=(-2,-1,1,2)
def tokens(w):
 return [(a+b,b-a) for a,b in zip(w[::2],w[1::2])]
def detect(w):
 k=len(w)//2
 fine=w[k:]==tuple(-x for x in w[:k][::-1])
 q=tokens(w);h=k//2
 left=q[:h][::-1];right=q[h:]
 coarse=all(a[0]==-b[0] for a,b in zip(left,right))
 absolute=coarse and all(abs(a[1])==abs(b[1]) for a,b in zip(left,right))
 signed=coarse and all(a[1]==b[1] for a,b in zip(left,right))
 assert signed==fine and (not fine or absolute) and (not absolute or coarse)
 return fine,coarse,absolute,signed
modes=('fine','sum','absolute','signed')
at={k:Counter() for k in (4,8)}
matrix=Counter();examples={}
for w in product(A,repeat=8):
 d=[0]*4
 for k in (4,8):
  f=detect(w[:k])
  for i,name in enumerate(modes):
   if f[i]:
    at[k][name]+=1
    if not d[i]:d[i]=k
  if f[2] and not f[0]:examples.setdefault(str(k),w[:k])
 matrix[tuple(d[:3])]+=1
 assert d[0]==d[3]
assert sum(matrix.values())==65536
print(json.dumps(dict(n=65536,front_exact=at,first_front=[dict(fine=f,coarse=c,absolute=a,n=n) for (f,c,a),n in sorted(matrix.items())],examples=examples)))
