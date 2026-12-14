from itertools import product
from collections import Counter,defaultdict
import json
sgn=lambda x:(x>0)-(x<0)
def parse(w,mode):
 p=w[:6];M=set(p)
 L=defaultdict(list);K=defaultdict(list)
 for a,b in zip(p,p[1:]):L[a].append(b)
 for a,b in zip(p,p[2:]):K[a].append(b)
 for i in range(6,len(w)):
  t=w[i];a,b=w[i-1],w[i-2]
  if mode=='swapped':a,b=b,a
  U,V=L[a],K[b]
  if t not in M or not U or not V:continue
  x,y=t not in U,t not in V
  k=(x or y) if mode=='or' else (x and y) if mode=='and' else x!=y
  if not k:continue
  if x==y:return i+1,0,0,t
  if y:U,V=V,U
  return i+1,sgn(len(U)*t-sum(U)),sgn(len(V)*t-sum(V)),t
 return 0,0,0,0
C=Counter();G={}
for w in product((-1,0,1),repeat=10):
 a,b,c,d=(parse(w,k) for k in ('xor','or','and','swapped'))
 C['total']+=1
 for k,n in [('xor',a),('or',b),('and',c),('swapped',d)]:
  C[k+'_emits']+=n[0]!=0
  C[k+'_front_diff']+=n[0]!=a[0]
 key=tuple(sorted(w[:6])),w[4:6],w[6:]
 G.setdefault(key,set()).add(a[0])
 if not a[0]:continue
 j,r,g,t=a
 assert parse(w[:j]+(1,)*(10-j),'xor')==a==parse(w[:j]+(-1,)*(10-j),'xor')
 assert parse(tuple(-x for x in w),'xor')==(j,-r,-g,-t)
 C['innovation_nonzero']+=r!=0
 C['vs_accept_inversions']+=r*g<0
 C['vs_accept_diff']+=r!=g
 C['vs_raw_inversions']+=r*t<0
 C['vs_raw_diff']+=r!=t
C['groups']=len(G);C['same_margins_distinct_front']=sum(len(s)>1 for s in G.values())
print(json.dumps(C))
