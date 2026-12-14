from collections import Counter,defaultdict
from itertools import product
A=(-1,0,1)
def parse(x):
 s=last=n=d=r=0
 for i,a in enumerate(x,1):
  s+=a
  if not d and abs(s)>=2:d=i
  if a:
   n+=bool(last and a!=last);last=a
   if not r and n>=2:r=i
  if d and r:return i,int(d<r)-int(r<d)
 return 0,0
C=Counter();S=defaultdict(set);W={}
for x in product(A,repeat=8):
 k,v=parse(x)
 if not k:continue
 C['closed']+=1
 C[str(v)]+=1
 p=list(x[:k]);u,w=[i for i,a in enumerate(p) if a][:2]
 p[u],p[w]=p[w],p[u]
 kk,vv=parse(p)
 C['same_front']+=k==kk
 C['front_absent']+=kk==0
 C['same_front_letter_change']+=k==kk and v!=vv
 C['same_front_opposite']+=k==kk and v*vv==-1
 g=(k,x[:k].count(-1),x[:k].count(1))
 S[g].add(v)
 if {-1,1}<=S[g]:W.setdefault('opposite_histogram',g)
 if k==kk and v*vv==-1:W.setdefault('opposite_after_swap',(x[:k],p,v,vv))
 assert parse(tuple(-a for a in x))==(k,v)
 for a in A:
  assert parse(x+(a,))==(k,v)
  C['append_check']+=1
print(dict(C),len(S),sum({-1,1}<=v for v in S.values()),W)
