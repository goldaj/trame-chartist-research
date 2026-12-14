from itertools import product
from collections import Counter
import json
A=(-2,-1,1,2)
P=list(product(A,repeat=2))
def parse(w,mode):
 code=[];unc=[]
 for i,(a,b) in enumerate(w):
  c=(1 if a>0 else -1) if a*b<0 else 0
  uncertain=min(abs(a),abs(b))<=1
  if mode!='exact' and uncertain:c=0
  code.append(c);unc.append(uncertain)
  if i and c*code[i-1]<0:return i+1,c
  if mode=='bridge' and i>=2 and unc[i-1] and c*code[i-2]<0:return i+1,c
 return 0,0
n=Counter();ex={}
for w in product(P,repeat=4):
 a,b,c=(parse(w,k) for k in ('exact','certified','bridge'));n['n']+=1
 for name,(k,v) in zip(('exact','certified','bridge'),(a,b,c)):
  n[name]+=bool(k)
  if k:assert parse(w[:k],name)==(k,v)
 if b[0]:
  assert 0<a[0]<=b[0] and 0<c[0]<=b[0]
 if b[0] and a[0]==b[0]:assert a[1]==b[1]
 if c[0] and a[0]==c[0]:assert a[1]==c[1]
 if a[0] and not b[0]:n['exact_lost']+=1
 if b[0]>a[0]>0:n['certified_delayed']+=1
 if c[0] and not b[0]:n['bridge_added']+=1
 if c[0] and not a[0]:n['bridge_not_exact']+=1;ex.setdefault('bridge_not_exact',(w,a,b,c))
 if c[0]>0 and b[0]>c[0]:n['bridge_earlier']+=1
print(json.dumps(dict(counts=n,examples=ex)))
