from itertools import product
from collections import Counter
import json

rows=list(product(range(-2,3),repeat=2))
sgn=lambda x:(x>0)-(x<0)
def token(net, marker, t, mode):
 if t<1: return None
 if mode=='widen' and (t<2 or marker):
  # q unbounded, f in [-2,+2]; if marker, q=0 excluded.
  return frozenset(sgn(f) for f in range(-2,3) if t<2 or net!=f)
 return frozenset(sgn(f) for f,q in rows if f+q==net and (t<2 or bool(q)==marker))
out=Counter()
for f,q in rows:
 net=f+q; marker=bool(q)
 assert token(net,marker,0,'bound') is None
 assert token(net,marker,1,'bound')==token(net,not marker,1,'bound')
 before=token(net,marker,1,'bound'); after=token(net,marker,2,'bound')
 assert sgn(f) in after and after <= before
 for label,x in {'t1':before,'t2':after,'t1_wide':token(net,marker,1,'widen'),'t2_wide':token(net,marker,2,'widen')}.items():
  assert sgn(f) in x
  out[label+'_certified']+=len(x)==1
 out['naive_net_wrong']+=sgn(net)!=sgn(f)
 out['naive_ignore_marked_wrong']+=(0 if marker else sgn(net))!=sgn(f)
print(json.dumps(dict(total=len(rows),**out)))
