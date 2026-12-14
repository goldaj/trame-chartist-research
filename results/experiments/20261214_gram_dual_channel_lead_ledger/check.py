from itertools import product
from collections import defaultdict, Counter, deque
A=(-1,0,1)
def parse(x,y):
 q={(sg,c):deque() for sg in (-1,1) for c in (0,1)}
 last={-1:0,1:0}
 for t,(a,b) in enumerate(zip(x,y),1):
  for c,v in enumerate((a,b)):
   if v:q[v,c].append(t)
  for sg in (-1,1):
   p,r=q[sg,0],q[sg,1]
   if p and r:
    u,v=p.popleft(),r.popleft()
    if u!=v:last[sg]=1 if u<v else -1
  if last[1]*last[-1]==-1:return t,last[1]
 return 0,0
C=Counter(); group=defaultdict(set); w={}
for x in product(A,repeat=4):
 for y in product(A,repeat=4):
  t,b=parse(x,y); tp,bp=parse(x,y[1::-1]+y[2:])
  C['time_changed']+=t!=tp
  C['letter_changed_at_same_close']+=bool(t and t==tp and b!=bp)
  if not t: continue
  C['closed']+=1
  C['emission_positive']+=b>0
  key=(t,x[:t].count(-1),x[:t].count(1),y[:t].count(-1),y[:t].count(1))
  if -b in group[key] and 'collision' not in w:w['collision']=(key,x[:t],y[:t],b)
  group[key].add(b)
  for a,c in product(A,repeat=2):
   assert parse(x+(a,),y+(c,))==(t,b)
   C['append_checks']+=1
  assert parse(y,x)==(t,-b)
print(dict(C),len(group),sum(len(s)>1 for s in group.values()),w)
