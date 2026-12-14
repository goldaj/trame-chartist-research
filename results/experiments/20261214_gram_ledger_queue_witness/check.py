from collections import Counter,deque
from itertools import product
A=(-1,0,1)
def replay(x,y,lifo):
 q={(sg,c):deque() for sg in (-1,1) for c in (0,1)}
 last={-1:0,1:0}; first=(0,0); C=Counter(); tr=[]
 for t,(a,b) in enumerate(zip(x,y),1):
  for c,v in enumerate((a,b)):
   if v:q[v,c].append(t)
  for sg in (-1,1):
   p,r=q[sg,0],q[sg,1]
   if p and r:
    u,v=(p.pop(),r.pop()) if lifo else (p.popleft(),r.popleft())
    C[sg]+=1
    if u!=v:last[sg]=1 if u<v else -1
  d=last[1] if last[1]*last[-1]==-1 else 0
  if d and first[0]==0:first=(t,d)
  tr.append((d,C[-1],C[1]))
 return first,tr
C=Counter(); W={}
for x in product(A,repeat=5):
 for y in product(A,repeat=5):
  (f,d),tf=replay(x,y,False); (l,e),tl=replay(x,y,True)
  assert all(a[1:]==b[1:] for a,b in zip(tf,tl))
  C['pair_counts_equal']+=len(tf)
  C['different_fronts']+=f!=l
  C['lifo_closed']+=bool(l)
  if l:
   assert replay(x+(0,),y+(0,),True)[0]==(l,e)
   C['append_checks']+=1
  if not f:continue
  assert replay(x+(0,),y+(0,),False)[0]==(f,d)
  C['append_checks']+=1
  C['fifo_closed']+=1
  a=tl[f-1][0]
  tag='same' if a==d else 'opposite' if a==-d else 'absent'
  C[tag]+=1
  if f==l:C['first_front_same_'+tag]+=1
  if tag=='opposite':W.setdefault(tag,(x[:f],y[:f],f,d,a))
print(dict(C),W)
