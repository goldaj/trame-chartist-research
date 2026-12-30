from itertools import product
from run import cross_tail
n=0;d=[0,0,0]
for a in product((-1,0,1),repeat=4):
 for b in product((-1,0,1),repeat=4):
  aa=list(a)*2;bb=list(b)*2;p=list(a)[::-1]*2;q=list(b)[::-1]*2
  x=cross_tail(aa,bb,p,q);y=cross_tail(aa,bb,p[1:]+p[:1],q[1:]+q[:1])
  d=[v+(x[j]!=y[j]) for j,v in enumerate(d)];n+=1
assert n==6561 and d==[5284,5284,5636]
print(n,d)
