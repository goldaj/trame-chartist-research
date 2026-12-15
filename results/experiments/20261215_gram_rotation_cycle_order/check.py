from itertools import product,combinations
from collections import defaultdict,Counter
import json
words=list(product(range(-2,3),repeat=4))
edges={'star':[(0,i) for i in range(1,4)],'chain':[(0,1),(1,2),(2,3)]}
edges['twin']=edges['chain']+[(0,1)]
edges['cycle']=edges['chain']+[(3,0)]
edges['all']=list(combinations(range(4),2));edges['clip2']=edges['exact']=edges['cycle']
def sig(w,k):
 q=0 if k=='exact' else 2 if k=='clip2' else 1
 v=[w[i]-w[j] for i,j in edges[k]]
 return tuple(max(-q,min(q,x)) for x in v) if q else tuple(v)
def winners(w):return tuple(j for j,v in enumerate(w) if v==max(w))
def rel(w):return tuple(v-w[0] for v in w)
result={}
for k in edges:
 W=defaultdict(set);R=defaultdict(set);N=Counter()
 for w in words:
    s=sig(w,k)
    assert s==sig(tuple(v+7 for v in w),k)
    W[s].add(winners(w));R[s].add(rel(w));N[s]+=1
 result[k]=dict(symbols=len(N),correct_winner=sum(N[s] for s in N if len(W[s])==1),
                correct_relative=sum(N[s] for s in N if len(R[s])==1),
                max_distinct_winner=max(map(len,W.values())))
assert result['chain']==result['twin']
assert result['all']['correct_winner']==result['exact']['correct_relative']==len(words)
a=(0,1,-1,2);b=(0,2,-1,1)
assert sig(a,"chain")==sig(b,"chain") and winners(a)!=winners(b)
print(json.dumps(dict(words=len(words),result=result),indent=2))
