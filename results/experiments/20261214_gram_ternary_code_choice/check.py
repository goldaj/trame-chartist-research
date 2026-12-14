from itertools import product
from fractions import Fraction
from collections import Counter,defaultdict
L=range(3)
def winners(v):
 m=max(v)
 return frozenset(i for i,e in enumerate(v) if e==m)
def front(x):
 H=[0]*3;M=[[0]*3 for _ in L];rep=0;a=b=Fraction(1)
 for t,j in enumerate(x):
  b*=Fraction(H[j]+1,t+3); H[j]+=1
  if t==0:a=Fraction(1,3);continue
  p=x[t-1];a*=Fraction(M[p][j]+1,sum(M[p])+3);M[p][j]+=1
  rep+=int(p==j)
  if a>=2*b:
   R=[2*(rep+1) if z==j else t-rep+2 for z in L]
   return t+1,winners(M[j]),winners(R),winners(H)
 return 0,None,None,None
C=Counter();S=defaultdict(set)
for x in product(L,repeat=8):
 k,m,r,h=front(x)
 if not k:continue
 C['emitted']+=1
 C['full_tie']+=len(m)>1
 C['repeat_tie']+=len(r)>1
 C['different_repeat']+=m!=r
 C['strict_repeat']+=not (m&r)
 C['different_histogram']+=m!=h
 C['strict_histogram']+=not (m&h)
 p=x[:k];K=(k,tuple(p.count(j) for j in L),sum(a==b for a,b in zip(p,p[1:])),p[-1])
 S[K].add(m)
 for a in L:
  assert front(x+(a,))==(k,m,r,h)
  C['append_checks']+=1
 k1,a,b,c=front(tuple((i+1)%3 for i in x))
 assert k1==k and all(frozenset((i+1)%3 for i in u)==v for u,v in [(m,a),(r,b),(h,c)])
print(dict(C),len(S),sum(len(s)>1 for s in S.values()),sum(any(not (a&b) for a in s for b in s) for s in S.values()))
