from itertools import product
from collections import Counter
import json

def mom(x,w):
 return sum(i*a for i,a in zip(x,w)),sum(w)
def true(x,n,d):
 z=[(v*d>n)-(v*d<n) for v in x if v*d!=n]
 return sum(a!=b for a,b in zip(z,z[1:]))
def cert(x):
 intervals=Counter((min(a,b),max(a,b)) for a,b in zip(x,x[1:]) if a!=b)
 corrections=Counter()
 i=0
 while i<len(x):
  j=i+1
  while j<len(x) and x[j]==x[i]:j+=1
  if i and j<len(x) and (x[i-1]-x[i])*(x[j]-x[i])<0:
   corrections[x[i]]+=1
  i=j
 return intervals,corrections
def eval(c,n,d):
 intervals,corrections=c
 open_count=sum(q for (l,h),q in intervals.items() if l*d<n<h*d)
 return open_count+(corrections[n//d] if n%d==0 else 0),open_count

m=Counter(); ex=None
for x in product((0,1,2),repeat=6):
 c=cert(x)
 for w in product((1,2),repeat=6):
  n,d=mom(x,w); value=true(x,n,d);a,b=eval(c,n,d)
  assert a==value
  m["paths_weights"]+=1
  m["strict_intervals_miss"]+=b!=value
  m["observed_center_tie"]+=any(v*d==n for v in x)
  for s in range(1,len(x)):
   p,q=mom(x[:s],w[:s]);r,t=mom(x[s:],w[s:])
   assert (p+r,q+t)==(n,d)
   local=true(x[:s],p,q)+true(x[s:],r,t)
   bridged=local+int((x[s-1]*d-n)*(x[s]*d-n)<0)
   m["splits"]+=1
   m["local_sum_miss"]+=local!=value
   m["local_bridge_miss"]+=bridged!=value
   if ex is None and bridged!=value and b!=value:
    ex=dict(x=x,w=w,split=s,center=[n,d],actual=value,interval_only=b,local=local,with_bridge=bridged)
assert ex is not None
print(json.dumps(dict(metrics=m,example=ex),indent=2))
