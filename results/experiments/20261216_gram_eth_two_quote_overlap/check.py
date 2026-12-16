from itertools import product
from collections import Counter
import json
out={}
for d in (0,1,2):
 c=Counter()
 cond=Counter()
 for e,b in product(range(-10,11),repeat=2):
  r=e-b
  if e<0 and r<0:cond[str((b>0)-(b<0))]+=1
  assert (e<0 and r<0)==(e<min(0,b))
  t={e<0 and r+err<0 for err in range(-d,d+1)}
  if e<0 and r+d<0:
   expected={True}
   c["certain_yes"]+=1
  elif e>=0 or r-d>=0:
   expected={False}
   c["certain_no"]+=1
  else:
   expected={False,True}
   c["ambiguous"]+=1
  assert t==expected
  c["pairs"]+=1
  if e*b<0:
   c["opposite_sign_pairs"]+=1
   c["opposite_sign_accepted_exact"]+=int(e<0 and r<0)
 out[d]=dict(counts=dict(c),btc_sign_no_residual=dict(cond))
print(json.dumps(out,indent=2))
