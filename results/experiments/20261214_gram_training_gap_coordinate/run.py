import numpy as np
import json
from collections import defaultdict,Counter
G=(lambda x:x,lambda x:x**3,np.log1p)
rng=np.random.default_rng(20261214)
def check(a,b,z):
 ms=[g(z)>(g(a)+g(b))*.5 for g in G]
 es=[g(z)>g(a) for g in G]
 assert all(np.array_equal(v,es[0]) for v in es)
 gap=(z>a)&(z<b)
 assert all(np.all(ms[0][~gap]==m[~gap]) for m in ms)
 return ms,es[0],gap
a,b=.24,.75
f=np.array([0,a,.48,.54,b,1])
M,_,_=check(a,b,f)
assert not np.array_equal(M[0],M[1]) and not np.array_equal(M[0],M[2])
out=defaultdict(list); skip=Counter()
for n in (8,32,128):
 for j in range(128):
  x=rng.random(n);z=rng.random(2048);y=z>.5
  lo=x[x<=.5];hi=x[x>.5]
  if not (len(lo) and len(hi)):skip[n]+=1;continue
  a,b=lo.max(),hi.min()
  m,endpoint,gap=check(a,b,z)
  assert all(np.array_equal(g(x)>(g(a)+g(b))*.5,x>.5) for g in G)
  out[n].append([float(gap.mean()),*(float((m[0]!=q).mean()) for q in m[1:]),
    *(float((q!=y).mean()) for q in m),float((endpoint!=y).mean())])
print(json.dumps(dict(columns=['gap','delta_cubic','delta_log','err_id','err_cube','err_log','err_endpoint'],
 counts={n:len(v) for n,v in out.items()},skipped=skip,means={n:np.mean(v,axis=0).tolist() for n,v in out.items()}),indent=2))
