from itertools import product
from collections import Counter,defaultdict
import json

unit=lambda n:(n+1)//3
s=lambda n:(n>0)-(n<0)
rows=list(product(range(1,10),repeat=2))
individual=defaultdict(set); bound=defaultdict(set)
for x,y in rows:
 individual[unit(x)].add(x)
 bound[unit(x),unit(y),unit(x+y)].add(x)
c=Counter()
for (x1,y1),(x2,y2) in product(rows,repeat=2):
 p1=(unit(x1),unit(y1),unit(x1+y1))
 p2=(unit(x2),unit(y2),unit(x2+y2))
 a={s(b-a) for a,b in product(individual[p1[0]],individual[p2[0]])}
 b={s(b-a) for a,b in product(bound[p1],bound[p2])}
 assert b<=a and s(x2-x1) in b
 n=s(p2[0]-p1[0])
 c['scenarios']+=1
 c['certified_before']+=len(a)==1
 c['certified_after']+=len(b)==1
 c['naive_wrong']+=n!=s(x2-x1)
 c['naive_unjustified_zero']+=n==0 and len(b)>1
 c['nonzero_parent_residual']+=p1[2]!=(p1[0]+p1[1])
print(json.dumps(c))
