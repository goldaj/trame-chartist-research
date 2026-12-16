from itertools import product
from collections import Counter
import json

N=8
bits=list(product((0,1),repeat=N))
summary={}
def sign(x):
 return int(x>0)-int(x<0)
for a in bits:
 edge=a[-1]-a[0]
 m=summary.setdefault(str(edge),Counter())
 for v in bits:
  pred=N*[0]; circ=N*[0]
  boundary=sum(v)*edge
  for s in range(N):
   r=v[-s:]+v[:-s] if s else v
   pred[s]=sum(x*y-u*w for x,y,u,w in zip(r,a[1:],a,r[1:]))
   circ[s]=pred[s]+r[-1]*a[0]-a[-1]*r[0]
  assert sum(pred)==boundary and sum(circ)==0
  centered=[N*p-boundary for p in pred]
  assert sum(centered)==0
  m["pairs"]+=1
  m["raw_nonzero_mean_pairs"]+=boundary!=0
  m["phase_zero_changed"]+=sign(pred[0])!=sign(centered[0])
  m["phase_all_changed"]+=sum(sign(p)!=sign(c) for p,c in zip(pred,centered))
  m["raw_neutral_phases"]+=sum(p==0 for p in pred)
  m["centered_neutral_phases"]+=sum(c==0 for c in centered)
  m["centered_sign_asymmetry_pairs"]+=sum(c>0 for c in centered)!=sum(c<0 for c in centered)
assert sum(m["pairs"] for m in summary.values())==4**N
print(json.dumps(summary,indent=2))
