from itertools import product
from collections import Counter
import json

def parse(word):
 closed=False; epoch=0; last=None; out=[]
 for x in word:
  if x=='C':
   if not closed:closed=True;last=None;out.append((epoch,'close',None))
   else:out.append((epoch,'duplicate_close',None))
  elif x=='R':
   if closed:epoch+=1;closed=False;out.append((epoch,'open',None))
   else:out.append((epoch,'contradiction',None))
  elif x=='?':
   out.append((epoch,'absent' if not closed else 'closed',None))
  elif closed:
   out.append((epoch,'contradiction',None))
  else:
   out.append((epoch,'read',x))
 return out

out=Counter()
for w in product((0,1,'?','C','R'),repeat=4):
 p=parse(w);out['words']+=1
 for i in range(1,5):
  assert parse(w[:i])==p[:i];out['prefix_checks']+=1
 last=carry=None; old_naive=None
 for x,(epoch,state,v) in zip(w,p):
  if state=='read':
   assert x in (0,1) and v==x
  else:
   assert v is None
  if state=='close': assert x=='C'
  if state=='open': assert x=='R' and epoch>0
  if x=='?' and carry is not None:out['carry_invents_observation']+=1
  if state in ('closed','close','contradiction') and carry is not None:out['carry_survives_closed_or_contradiction']+=1
  if state!='read' and x in (0,1):out['numeric_after_close']+=1
  if x=='?' and old_naive==1:out['false_fall_zero_fill']+=1
  if x in (0,1):carry=x
  old_naive=0 if x=='?' else x if x in (0,1) else None
print(json.dumps(out))
