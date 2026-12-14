from itertools import product
from collections import Counter
import json
sgn=lambda x:(x>0)-(x<0)
def close(w,rule):
 for end in range(5,len(w)+1):
  u=w[end-2:end]
  if u[0]==u[1]:continue
  for old in reversed(range(end-4)):
   v=w[old:old+2]
   if v[0]==v[1]:continue
   if ((v==u) if rule=='strict' else (sorted(v)==sorted(u)) if rule=='anagram' else v[1]==u[1]):
    return (end,old,sgn(sum(w[old+2:end-2])))
 return (0,-1,0)
C=Counter();groups={}
for w in product((-1,0,1),repeat=8):
 a,b,c=(close(w,x) for x in ('strict','anagram','last'))
 C['total']+=1
 for name,z in [('strict',a),('anagram',b),('last',c)]:
  C[name+'_emission']+=z[0]>0
  C[name+'_changed_vs_strict']+=z[0]!=a[0]
 if a[0]:
  e,j,s=a
  assert close(w[:e]+(1,)*(len(w)-e),'strict')==a==close(w[:e]+(-1,)*(len(w)-e),'strict')
  assert close(tuple(-x for x in w),'strict')==(e,j,-s)
  C['bridge_nonzero']+=s!=0
  C['bridge_vs_net_inversions']+=s*sgn(sum(w[:e]))<0
  C['bridge_vs_last_inversions']+=s*w[e-1]<0
 k=tuple(sorted(w)),w[-2:],b[0]
 groups.setdefault(k,set()).add(a[0])
C['groups']=len(groups)
C['groups_with_distinct_strict_front']=sum(len(s)>1 for s in groups.values())
print(json.dumps(C))
