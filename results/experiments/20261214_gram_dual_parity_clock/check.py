from itertools import product,accumulate
from collections import Counter
import json
sign=lambda x:(x>0)-(x<0)
def close(w,gate=True):
 a=b=v=0
 for i,x in enumerate(w,1):
  a+=abs(x)==1;b+=abs(x)==2;v+=abs(x)
  if i>=2 and v>=4 and (not gate or a%2==b%2):return i
def symbol(w,i):
 p=list(accumulate(w[:i]));return sign(sum(p))
C=Counter()
for w in product(range(-2,3),repeat=6):
 i,j=close(w),close(w,False)
 C['total']+=1
 if i!=j:C['changed']+=1
 if not i and j:C['extra_expiry']+=1
 if not i:continue
 C['emitted']+=1
 s=symbol(w,i)
 assert i==close(tuple(-x for x in w)) and s==-symbol(tuple(-x for x in w),i)
 assert i==close(w[:i])==close(w[:i]+(2,)*(6-i))==close(w[:i]+(-2,)*(6-i))
 assert s==symbol(w[:i],i)
 C['vs_net_inversions']+=s*sign(sum(w[:i]))<0
 C['vs_final_inversions']+=s*sign(w[i-1])<0
 C['same_prefix_baseline']+=i==j
 C['sign_changes_at_changed_front']+=i!=j and s*symbol(w,j)<0
print(json.dumps(C))
