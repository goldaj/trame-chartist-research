from itertools import product
from collections import Counter
import json
def parse(w,mode):
 ids=[i for i,x in enumerate(w) if x]
 for j in range(2,len(ids)):
  a,b,c=ids[j-2:j+1]
  if w[a]==w[c]==-w[b] and (mode!='time' or c-a<=3):
   return c+1
 return 0
n=Counter();ex={}
for w in product((-1,0,1),repeat=8):
 a=parse(w,'time');b=parse(w,'activity');c=parse(w,'free')
 assert b==c and (not a or 0<b<=a)
 for mode,k in [('time',a),('activity',b)]:
  if k:assert parse(w[:k],mode)==k
 n['all_words']+=1;n['time']+=bool(a);n['activity']+=bool(b)
 n['same']+=bool(a and a==b)
 n['activity_earlier']+=bool(a and b<a)
 n['activity_only']+=bool(b and not a)
 if b and not a:ex.setdefault('activity_only',w)
 if a and b<a:ex.setdefault('activity_earlier',w)
print(json.dumps(dict(counts=n,examples=ex)))
