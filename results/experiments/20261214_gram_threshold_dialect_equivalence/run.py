from itertools import product
from collections import Counter
import json
def fam(v):
 n=len(v);full=(1<<n)-1
 out={0,full}
 for t in set(v):
  mask=sum(1<<j for j,z in enumerate(v) if z>t)
  out.update((mask,full^mask))
 return out
def order(x,y):
 d={};inc=True;dec=True
 for a,b in zip(x,y):
  if a in d and d[a]!=b:return False
  d[a]=b
 a=[d[k] for k in sorted(d)]
 return all(p<=q for p,q in zip(a,a[1:])) or all(p>=q for p,q in zip(a,a[1:]))
def run():
 a=list(product(range(3),repeat=5))
 f={x:fam(x) for x in a}
 c=Counter()
 for x in a:
  for y in a:
   truth=f[y]<=f[x]
   assert truth==order(x,y)
   c["pairs"]+=1
   c["included"]+=truth
   c["equal"]+=f[y]==f[x]
   c["strict_inclusion"]+=truth and f[y]!=f[x]
   cut=(0,1,2,4)
   xx=tuple(x[j] for j in cut);yy=tuple(y[j] for j in cut)
   c["equal_only_under_mask"]+=fam(xx)==fam(yy) and f[x]!=f[y]
 x=(0,1,2,3,4);y=(0,3,2,1,4);cut=(0,2,4)
 assert fam(x)!=fam(y) and fam(tuple(x[j] for j in cut))==fam(tuple(y[j] for j in cut))
 return c
if __name__=="__main__":
 print(json.dumps(run(),indent=2))
