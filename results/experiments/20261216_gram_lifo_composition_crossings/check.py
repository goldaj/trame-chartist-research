from itertools import product,combinations, chain
from collections import Counter
import json

def cert(xs):
 pos=0; last={}
 for i,x in enumerate(xs):
  if x:
   pos+=x
   last[pos,x]=i
 return (len(xs),pos,last)
def combine(a,b):
 n,d,u=a; m,e,v=b
 return n+m,d+e,{**u,**{(d+lev,sg):i+n for (lev,sg),i in v.items()}}
def fromcert(c):
 _,d,last=c
 s=(d>0)-(d<0)
 return tuple(last[k*s,s] for k in range(1,abs(d)+1))
def stack(items):
 out=[]
 for i,s in items:
  if not s:continue
  if out and out[-1][1]!=s:out.pop()
  else:out.append((i,s))
 return out

m=Counter(); distribution=Counter(); ex=None
for x in product((-1,0,1),repeat=8):
 base=cert(x)
 truth=stack(enumerate(x))
 dist=len(base[2]); distribution[dist]+=1
 assert fromcert(base)==tuple(i for i,s in truth)
 for j in range(1,8):
  a,b=cert(x[:j]),cert(x[j:])
  both=combine(a,b)
  assert both==base
  local=stack(chain(stack(enumerate(x[:j])),stack(enumerate(x[j:],j))))
  assert [s for _,s in local]==[s for _,s in truth]
  m["cuts"]+=1
  if local!=truth:
   m["survivor_identity_diff"]+=1
   if ex is None and len(truth)==1:
    ex=dict(path=x,cut=j,naive=local,truth=truth)
for x in product((-1,0,1),repeat=6):
 for i,j in combinations(range(1,6),2):
  a,b,c=cert(x[:i]),cert(x[i:j]),cert(x[j:])
  assert combine(a,combine(b,c))==combine(combine(a,b),c)==cert(x)
  m["associativity_checks"]+=1
assert ex
print(json.dumps(dict(metrics=m,certificate_cardinality=distribution,example=ex),indent=2))
