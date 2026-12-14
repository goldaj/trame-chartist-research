from itertools import product
from collections import Counter,defaultdict
import json

def parse(s):
 z=[];out=[]
 for i,a in enumerate(s):
  if a:z.append(a)
  if len(z)==3:
   r=(z[0]!=z[1])+(z[1]!=z[2])
   q=(z[0]!=z[2])+(z[2]!=z[1])
   out.append((i,r,q,tuple(sorted(z))));z=[]
 return out
M=Counter(); B=defaultdict(set)
for s in product((-1,0,1),repeat=6):
 x=parse(s);M['words']+=1
 for n in range(7):
  assert parse(s[:n])==[v for v in x if v[0]<n]
  M['prefix_checks']+=1
 for i,r,q,z in x:
  M['tokens']+=1;M['order_disagrees']+=r!=q
  B[(i,z)].add(r)
M['same_histogram_and_time_collisions']=sum(len(y)>1 for y in B.values())
print(json.dumps(M))
