from itertools import product,accumulate
from collections import Counter
import json
sign=lambda x:(x>0)-(x<0)
def close(w,rule):
 u=v=0
 for i,x in enumerate(accumulate(w),1):
  u+=x>0;v+=x<0
  if x!=0:continue
  if (u==v and u>0) if rule=='strict' else (u>0 and v>0) if rule=='two' else u+v>0:
   p=list(accumulate(w[:i]));return i,sign(sum(p)),sign(max(p)+min(p)),sign(w[i-1])
 return 0,0,0,0
C=Counter();groups={}
for w in product(range(-2,3),repeat=7):
 a,b,c=(close(w,k) for k in ('strict','two','simple'))
 C['total']+=1
 for name,r in [('strict',a),('two',b),('simple',c)]:
  C[name+'_emits']+=r[0]>0
  C[name+'_fronts_changed']+=r[0]!=a[0]
 if not a[0]:continue
 t,l,d,n=a
 assert close(w[:t]+(2,)*(len(w)-t),'strict')==a==close(w[:t]+(-2,)*(len(w)-t),'strict')
 assert close(tuple(-v for v in w),'strict')==(t,-l,-d,-n)
 C['letter_nonzero']+=l!=0
 C['vs_extreme_inverse']+=l*d<0
 C['vs_extreme_diff']+=l!=d
 C['vs_last_inverse']+=l*n<0
 k=t,tuple(sorted(w[:t])),n
 groups.setdefault(k,set()).add(l)
C['groups']=len(groups);C['same_margins_different_letter']=sum(len(s)>1 for s in groups.values())
print(json.dumps(C))
