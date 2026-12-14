from itertools import product,combinations
from collections import Counter
import json

sgn=lambda d:(d>0)-(d<0)
def update(p,n,h,l,v):
 p=(p+1) if v==1 else 0;n=(n+1) if v==-1 else 0
 return p,n,max(p,h),max(n,l)
def end(y,chosen):
 z=(0,0,0,0)
 for i,v in enumerate(y):z=update(*z,v if i in chosen else 0)
 return sgn(z[2]-z[3])
C=Counter()
for x in product(range(3),repeat=6):
 r=sorted(x)[-3]; fixed={i for i,a in enumerate(x) if a>r};tie=[i for i,a in enumerate(x) if a==r]
 k=3-len(fixed); choices=[fixed|set(q) for q in combinations(tie,k)]
 for y in product((-1,1),repeat=6):
  states={(0,0,0,0,0)}
  for i,s in enumerate(y):
   N=set()
   for used,p,n,h,l in states:
    if i in fixed:N.add((used,*update(p,n,h,l,s)))
    else:
     N.add((used,*update(p,n,h,l,0)))
     if i in tie and used<k:N.add((used+1,*update(p,n,h,l,s)))
   states=N
  pot={sgn(h-l) for j,p,n,h,l in states if j==k}
  brute={end(y,q) for q in choices}
  assert pot==brute
  net={sgn(sum(y[i] for i in q)) for q in choices}
  C['cases']+=1; C['ambiguous_run']+=len(pot)>1;C['ambiguous_only_run']+=len(pot)>1 and len(net)==1
  C['ambiguous_only_net']+=len(net)>1 and len(pot)==1
  first=end(y,choices[0]);last=end(y,choices[-1])
  C['first_last_differ']+=first!=last;C['first_last_agree_but_ambiguous']+=first==last and len(pot)>1
print(json.dumps(C))
