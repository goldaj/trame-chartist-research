from itertools import product
from fractions import Fraction
from collections import Counter,defaultdict
def s(x):return int(x>0)-int(x<0)
def parse(x):
 n=[0,0]; t=[[0,0],[0,0]]; r=[0,0]
 den=mc=rr=Fraction(1); f=(0,0,0); g=0
 for i,a in enumerate(x):
  den*=Fraction(n[a]+1,sum(n)+2);n[a]+=1
  if i==0:mc=rr=Fraction(1,2);continue
  p=x[i-1];mc*=Fraction(t[p][a]+1,sum(t[p])+2);t[p][a]+=1
  z=int(a==p);rr*=Fraction(r[z]+1,sum(r)+2);r[z]+=1
  assoc=s((t[1][1]+1)*(sum(t[0])+2)-(t[0][1]+1)*(sum(t[1])+2))
  if not f[0] and mc>=2*den:f=(i+1,assoc,s(r[1]-r[0]))
  if not g and rr>=2*den:g=i+1
  if f[0] and g:break
 return f,g
C=Counter();S=defaultdict(set)
for x in product((0,1),repeat=11):
 (f,v,w),g=parse(x)
 C['repeat_fronts']+=bool(g)
 if not f:continue
 C['markov_fronts']+=1
 C['same_front']+=f==g
 C['opposite_same_markov_front']+=v*w==-1
 C['different_same_markov_front']+=v!=w
 C['tie_markov']+=v==0
 p=x[:f];S[(f,sum(p),sum(a!=b for a,b in zip(p,p[1:])) )].add(v)
 assert parse(tuple(1-a for a in x))[0]==(f,v,w)
 for a in (0,1):
  assert parse(x+(a,))[0]==(f,v,w)
  C['append_checks']+=1
print(dict(C),len(S),sum(len(s)>1 for s in S.values()))
