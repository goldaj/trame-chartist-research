from itertools import product
from collections import Counter,defaultdict
import json
sign=lambda x:(x>0)-(x<0)
def parse(w,mode):
 prior=w[:5];M=set(prior);C=defaultdict(list)
 for a,b in zip(prior,prior[1:]):
  if mode=='reverse':a,b=b,a
  C[a].append(b)
 for i in range(5,len(w)):
  t=w[i];parent=w[i-1]
  if mode=='marginal':
   if t not in M:return i+1,0,t,0
   continue
  S=C[parent]
  if S and t in M and t not in S:
   return i+1,sign(len(S)*t-sum(S)),t,sign(5*t-sum(prior))
 return 0,0,0,0
C=Counter();groups={}
for w in product((-1,0,1),repeat=9):
 a,b,c=(parse(w,k) for k in ('strict','reverse','marginal'))
 C['total']+=1
 for k,q in [('strict',a),('reverse',b),('marginal',c)]:
  C[k+'_emit']+=q[0]>0
  C[k+'_different']+=q[0]!=a[0]
 key=tuple(sorted(w[:5])),w[4],w[5:]
 groups.setdefault(key,set()).add(a[0])
 if not a[0]:continue
 j,u,v,q=a
 assert parse(w[:j]+(1,)*(9-j),'strict')==a==parse(w[:j]+(-1,)*(9-j),'strict')
 assert parse(tuple(-x for x in w),'strict')==(j,-u,-v,-q)
 C['innovation_nonzero']+=u!=0
 C['vs_raw_inverse']+=u*v<0
 C['vs_raw_different']+=u!=v
 C['vs_marginal_mean_inverse']+=u*q<0
 C['vs_marginal_mean_different']+=u!=q
C['groups']=len(groups);C['same_margins_distinct_front']=sum(len(s)>1 for s in groups.values())
print(json.dumps(C))
