from itertools import product
from collections import defaultdict, Counter
import json

rows=list(product(range(-1,2),repeat=3))
sgn=lambda x:(x>0)-(x<0)
models={'R':lambda d,g:(sgn(d),sgn(g)), 'N':lambda d,g:d+g}
targets={'net_sign':lambda d,g:sgn(d+g),'reversal':lambda d,g:d*g<0,'net_exact':lambda d,g:d+g,'growth_exact':lambda d,g:g}
out={}
for model,token in models.items():
 n=len({token(r-o,z-r) for o,r,z in rows})
 assert n<=9
 info={'symbols':n}
 for name,f in targets.items():
  g=defaultdict(Counter)
  for a,b,c in rows:
   d=b-a; v=c-b;g[(a,token(d,v))][f(d,v)]+=1
  info[name]={'maximum_correct':sum(max(x.values()) for x in g.values()),
              'certified':sum(sum(x.values()) for x in g.values() if len(x)==1)}
 out[model]=info
print(json.dumps(out))
