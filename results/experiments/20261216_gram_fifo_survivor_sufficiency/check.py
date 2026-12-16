from itertools import product,accumulate
from collections import defaultdict, Counter
import json
N,H=10,5
def signs(x):
 return (x>0)-(x<0)
def survivors(xs,fifo):
 s=[];b=0
 for i,x in enumerate(xs):
  if not x:continue
  if s and x!=b:
   s.pop(0 if fifo else -1)
  else:
   s.append(i);b=x
 return tuple(s)
def age(xs):
 return sum(i<H for i in xs)
cells=defaultdict(set); exact={}
example=None;m=Counter()
for xs in product((-1,0,1),repeat=N):
 m["paths"]+=1
 d=sum(xs); b=signs(d); k=abs(d)
 recent=0 if b==0 else xs[H:].count(b)
 fif=survivors(xs,True);lif=survivors(xs,False)
 path=list(accumulate((0,)+tuple(x*b for x in xs)))
 levels=tuple(max(i for i in range(N) if path[i]==h-1 and path[i+1]==h) for h in range(1,k+1))
 last=tuple(i for i,x in enumerate(xs) if x==b)[-k:] if k else ()
 assert fif==last and lif==levels
 assert all(a<=c for a,c in zip(lif,fif))
 assert age(fif)==max(0,k-recent)
 m["position_different"]+=fif!=lif
 m["age_count_different"]+=age(fif)!=age(lif)
 m["age_token_different"]+=signs(2*age(fif)-k)!=signs(2*age(lif)-k)
 cell=(d,recent); cells[cell].add(age(lif))
 key=(d,recent,fif)
 initial=exact.setdefault(key,(xs,lif))
 if example is None and d>0 and signs(2*age(lif)-k)!=signs(2*age(initial[1])-k):
  example=dict(net=d,recent=recent,path1=initial[0],path2=xs,fifo=fif,lifo1=initial[1],lifo2=lif)
assert example is not None
print(json.dumps(dict(metrics=m,cells=len(cells),ambiguous_lifo_age=sum(len(q)>1 for q in cells.values()),example=example),indent=2))
