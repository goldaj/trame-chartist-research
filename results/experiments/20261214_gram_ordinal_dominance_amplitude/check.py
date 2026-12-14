from itertools import product,accumulate
from collections import Counter
L=(-2,-1,0,1,2)
def sign(x):return (x>0)-(x<0)
def at(p,j):
 a,b=p[j-6:j-3],p[j-3:j]
 return sum(sign(y-x) for x in a for y in b),sum(b)-sum(a)
def lev(x):return (0,*accumulate(x))
def front(x):
 p=lev(x)
 for j in range(6,len(p)+1):
  r,m=at(p,j)
  if abs(r)>=3:return j,r,m
 return 0,0,0
C=Counter();W={}
for x in product(L,repeat=6):
 j,r,m=front(x)
 if not j:continue
 C['emits']+=1
 C['mean_opposite']+=r*m<0;C['mean_neutral']+=m==0
 if r*m<0:W.setdefault('opposite',(x[:j-1],r,m))
 p=x[:j-1]; q=list(p);i=max(range(len(q)),key=lambda i:abs(q[i]))
 q[i]+=2*sign(q[i])
 a,b=at(lev(q),j);c,d=at(lev(tuple(map(sign,p))),j)
 C['shock_mean_changed']+=sign(b)!=sign(m)
 C['shock_rank_changed']+=sign(a)!=sign(r)
 C['shock_mean_opposite']+=b*m<0
 C['shock_rank_opposite']+=a*r<0
 C['unit_rank_below_threshold']+=abs(c)<3
 C['unit_rank_opposite']+=c*r<0
 C['unit_rank_neutral']+=c==0
print(dict(C),W)
