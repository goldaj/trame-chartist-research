from itertools import product
from collections import Counter
import json
sign=lambda x:(x>0)-(x<0)
def close(w,rule):
 d=area=qa=qb=sa=sb=0
 seen=False
 for t,(a,b) in enumerate(w,1):
  d+=a-b;sa+=a;sb+=b
  if not seen and d:seen=True
  if not seen:continue
  area+=d;qa+=a!=0;qb+=b!=0
  if ((a==b and a!=0) if rule=='letters' else (not d and (rule=='simple' or (qa>0 and qb>0)))):
   return t,sign(area),sign(a-b),sign(sa+sb)
  if not d and rule=='strict':
   area=qa=qb=0;seen=False
 return 0,0,0,0
C=Counter();alphabet=list(product((-1,0,1),repeat=2))
for w in product(alphabet,repeat=5):
 a=close(w,'strict');b=close(w,'simple');c=close(w,'letters')
 C['total']+=1
 for k,s in [('strict',a),('simple',b),('letters',c)]:
  C[k+'_emit']+=s[0]>0
  C[k+'_different']+=s[0]!=a[0]
 if not a[0]:continue
 t,l,d,n=a
 assert close(w[:t]+((1,-1),)*(5-t),'strict')==a==close(w[:t]+((-1,1),)*(5-t),'strict')
 assert close(tuple((b,a) for a,b in w),'strict')==(t,-l,-d,n)
 C['letter_nonzero']+=l!=0
 C['vs_final_diff_strict_inversions']+=l*d<0
 C['vs_sum_strict_inversions']+=l*n<0
 C['vs_final_diff_zero']+=l!=d and l*d==0
 C['simple_alias']+=b[0]==t
print(json.dumps(C))
