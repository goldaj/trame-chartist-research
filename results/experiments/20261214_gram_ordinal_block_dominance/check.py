from itertools import product,accumulate
from collections import Counter,defaultdict
L=(-1,0,1)
def sign(x):return (x>0)-(x<0)
def parse(p):
 for j in range(6,len(p)+1):
  a,b=p[j-6:j-3],p[j-3:j]
  s=sum(sign(y-x) for x in a for y in b)
  if abs(s)>=3:return j-1,sign(s),sign(sum(b)-sum(a))
 return 0,0,0
C=Counter();S=defaultdict(set);W=[]
for x in product(L,repeat=9):
 p=(0,*accumulate(x)); t,d,m=parse(p)
 assert parse(tuple(3*v+7 for v in p))==(t,d,m)
 if not t:continue
 C['close']+=1
 C['strict_opposite']+=d*m==-1
 C['average_neutral']+=m==0
 key=(t,x[:t].count(-1),x[:t].count(1),m)
 S[key].add(d)
 if d*m==-1 and not W:W=[p[:t+1],d,m]
 for v in L:
  assert parse(p+(p[-1]+v,))==(t,d,m);C['append']+=1
print(dict(C),len(S),sum(len(s)>1 for s in S.values()),W)
