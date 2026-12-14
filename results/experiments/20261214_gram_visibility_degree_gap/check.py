from itertools import product,accumulate
from collections import Counter,defaultdict
A=(-1,0,1)
def parse(y):
 f=h=degree=letter=0
 for t in range(1,len(y)):
  a=b=0
  for i in range(t):
   H=all(y[j]<min(y[i],y[t]) for j in range(i+1,t))
   N=all(y[j]*(t-i)<y[i]*(t-j)+y[t]*(j-i) for j in range(i+1,t))
   assert not H or N
   a+=N;b+=H
  if not f and a>=3:f,degree,letter=t,a,min(3,b)
  if not h and b>=3:h=t
  if f and h:break
 return f,degree,letter,h
C=Counter();S=defaultdict(set)
for x in product(A,repeat=7):
 y=(0,*accumulate(x))
 f,d,l,h=parse(y)
 assert parse(tuple(3*v-11 for v in y))==(f,d,l,h)
 if h: assert 0<f<=h
 C['horizontal_closures']+=bool(h)
 if not f:continue
 C['oblique_closures']+=1
 C['same_front']+=f==h
 C['later_horizontal']+=h>f
 C[f'letter_{l}']+=1
 S[(f,d,x[:f].count(-1),x[:f].count(1))].add(l)
 for a in A:
  assert parse(y+(y[-1]+a,))[:3]==(f,d,l)
  C['append_checks']+=1
print(dict(C),len(S),sum(len(s)>1 for s in S.values()))
