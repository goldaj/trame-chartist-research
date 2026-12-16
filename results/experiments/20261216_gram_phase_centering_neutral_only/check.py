from itertools import product
from collections import Counter
import json

def sg(x):
 return int(x>0)-int(x<0)
def tok(d,e):
 return "lead" if d>0 else "lag" if d<0 else ("neutral_left" if e<0 else "neutral_right" if e>0 else "neutral_even")
def decode(t,k):
 if t=="lead":return (1,1)
 if t=="lag":return (-1,-1)
 return (0,0 if not k else 1 if t=="neutral_left" else -1 if t=="neutral_right" else 0)

stats={}
for n in range(2,33):
 for k,e,d in product(range(n+1),(-1,0,1),range(-n,n+1)):
  r=sg(d); c=sg(n*d-k*e)
  tag="none" if k==0 else "all" if k==n else "strict"
  h=stats.setdefault(tag,Counter())
  h["cases"]+=1
  h["changed"]+=r!=c
  h["opposite"]+=r*c==-1
  h["affirmed_to_neutral"]+=r!=0 and c==0
  if tag!="all":
   assert decode(tok(d,e),k)==(r,c)
   if r!=c: assert d==0 and c==-e and k>0
  assert r*c!=-1

n=8; bits=list(product((0,1),repeat=n))
emp=Counter(); kinds=Counter()
for v in bits:
 k=sum(v)
 if k>2:continue
 for a in bits:
  e=a[-1]-a[0]
  emp["pairs"]+=1
  for s in range(n):
   z=v[-s:]+v[:-s] if s else v
   d=sum(x*y-p*q for x,y,p,q in zip(z,a[1:],a,z[1:]))
   t=tok(d,e)
   raw,cen=decode(t,k)
   assert raw==sg(d) and cen==sg(n*d-k*e)
   emp["phases"]+=1
   emp["changed"]+=raw!=cen
   emp["phase0_changed"]+=s==0 and raw!=cen
   kinds[t]+=1
print(json.dumps(dict(algebra=stats,quartile_fixture=emp,tokens=kinds),indent=2))
