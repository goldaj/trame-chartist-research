from itertools import product
from collections import defaultdict,Counter
import json
sgn=lambda x:(x>0)-(x<0)
def parse(w,mode):
 base=defaultdict(list);exact=defaultdict(list)
 marks=[a[1] for a in w[:3]]
 if mode=='reverse': marks.reverse()
 for i,((a,_),(b,_)) in enumerate(zip(w[:3],w[1:4])):
  if mode=='activity':a=0
  base[a].append(b)
  exact[a,marks[i]].append(b)
 for i in range(4,len(w)):
  t=w[i][0];a,k=w[i-1]
  if mode=='activity':a=0
  A,B=exact[a,k],base[a]
  if A and t in B and t not in A:
   return i+1,sgn(len(A)*t-sum(A)),sgn(len(B)*t-sum(B)),t
 return 0,0,0,0
C=Counter();K={}
alphabet=tuple(product((-1,0,1),(0,1)))
for w in product(alphabet,repeat=7):
 a,b,c=(parse(w,k) for k in ('strict','reverse','activity'))
 C['total']+=1
 for k,q in [('strict',a),('reverse',b),('activity',c)]:
  C[k+'_emit']+=q[0]>0
  C[k+'_front_diff']+=q[0]!=a[0]
 if len({v for _,v in w})==1:
  assert not a[0]
  C['constant_check']+=1
 if not a[0]:continue
 t,i,j,r=a
 assert parse(w[:t]+((1,1),)*(7-t),'strict')==a==parse(w[:t]+((-1,0),)*(7-t),'strict')
 assert parse(tuple((-x,m) for x,m in w),'strict')==(t,-i,-j,-r)
 C['innovation_nonzero']+=i!=0
 C['vs_wide_inverse']+=i*j<0
 C['vs_wide_diff']+=i!=j
 C['vs_raw_diff']+=i!=r
print(json.dumps(C))
