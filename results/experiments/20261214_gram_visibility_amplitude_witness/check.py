from itertools import product,accumulate
from collections import Counter,defaultdict
A=(-2,-1,0,1,2)
def degrees(y,t):
 a=b=0
 for i in range(t):
  H=all(y[j]<min(y[i],y[t]) for j in range(i+1,t))
  N=all(y[j]*(t-i)<y[i]*(t-j)+y[t]*(j-i) for j in range(i+1,t))
  assert not H or N
  a+=N;b+=H
 return a,b
def parse(x):
 y=(0,*accumulate(x));f=l=nh=0
 for t in range(1,len(y)):
  a,b=degrees(y,t)
  if not f and a>=3:f,l=t,b
  if not nh and b>=3:nh=t
  if f and nh:break
 return f,l,nh
C=Counter();S=defaultdict(set);U=defaultdict(set);witness=None
for x in product(A,repeat=6):
 f,l,nh=parse(x)
 C['native_horizontal']+=bool(nh)
 if not f:continue
 C['native_oblique']+=1
 C['front_match']+=f==nh
 x0=tuple(int(a>0)-int(a<0) for a in x[:f])
 a,b=degrees((0,*accumulate(x0)),f)
 C['horizontal_changed_at_same_front']+=l!=b
 C['horizontal_ge3']+=l>=3
 C['unit_oblique_below3']+=a<3
 if l>=3 and witness is None:witness=(x[:f],l,b)
 k=(f,tuple(x[:f].count(a) for a in A))
 S[k].add(l)
 U[k].add(b)
 for a in (-2,0,2):
  assert parse(x+(a,))[:2]==(f,l)
  C['append_checks']+=1
print(dict(C),len(S),sum(len(s)>1 for s in S.values()),sum(len(s)>1 for s in U.values()),witness)
