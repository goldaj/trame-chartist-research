from itertools import product
from collections import Counter
A=(-1,0,1)
def kind(z):
 v=[a for a in z if a]
 return len(v)==3 and v[0]==v[2] and v[0]!=v[1]
def parse(z,m):
 b=s=prev=0
 for i,a in enumerate(z,1):
  s+=a
  if a:b+=int(prev!=0 and a!=prev);prev=a
  closed=abs(s)>=2 if m else b>=2
  if closed or i==5:return i,not closed,(s>0)-(s<0)
C=Counter();examples={}
for x in product(A,repeat=9):
 p=x[:3];z=x[3:]; h=p[1::-1]+p[2:]
 dual=len(set(p)-{0})==2
 assert dual==(sum(a!=0 for a in p)>abs(sum(p)))
 a=kind(p);b=kind(h)
 j=parse(z,a);k=parse(z,b);l=parse(z,dual)
 C['choose_vs_swap']+=a!=b
 C['choose_vs_counts']+=a!=dual
 C['front_vs_swap']+=j[0]!=k[0]
 C['expiry_vs_swap']+=j[1]!=k[1]
 C['same_front_different_sign']+=j[0]==k[0] and j[2]!=k[2]
 C['front_vs_counts']+=j[0]!=l[0]
 if j[0]!=k[0]:examples.setdefault('swap_front',(p,h,z[:max(j[0],k[0])],j,k))
print(dict(C),examples)
