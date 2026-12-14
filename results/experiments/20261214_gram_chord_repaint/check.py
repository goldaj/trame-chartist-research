from itertools import product,accumulate
from collections import Counter
import json
def token(w,repaint):
 n=len(w);z=list(accumulate(w));v=list(accumulate(map(abs,w)))
 for k in range(4,n+1):
  d=n if repaint else k
  u=[d*z[j]-(j+1)*z[d-1] for j in range(k-1)]
  mx,mn=max(u),min(u)
  if 8*mx>=d*v[k-1] and -8*mn>=d*v[k-1]:
   return k,int(mx>-mn)-int(mx<-mn)
 return 0,0
c=Counter();ex={}
for w in product((-2,-1,1,2),repeat=8):
 a,x=token(w,False);b,y=token(w,True)
 c['n']+=1;c['causal']+=bool(a);c['repaint']+=bool(b)
 if a:assert token(w[:a],False)==(a,x)
 if a and not b:key='deleted'
 elif b and not a:key='invented'
 elif a and b and a!=b:key='earlier' if b<a else 'later'
 elif a and b and a==b:key='same'
 else:key='neither'
 c[key]+=1
 if key not in ('same','neither'):ex.setdefault(key,(w,(a,x),(b,y)))
 if a and a==b and x*y<0:
  c['same_front_opposite']+=1;ex.setdefault('opposite',(w,(a,x),(b,y)))
assert c['n']==65536 and c['causal']==c['same']+c['deleted']+c['earlier']+c['later']
print(json.dumps(dict(counts=c,examples=ex)))
