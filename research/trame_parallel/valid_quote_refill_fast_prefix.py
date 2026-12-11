import json
from collections import Counter
from random import Random
from research.trame_parallel import h1_quote_refill_second_grid_features as f
S=f.S
def run():
 rng=Random(1337)
 paths=[]
 for _ in range(80):
  t=0; seq=[]
  for _ in range(42):
   t+=rng.choice([0,1,1,2,4,5,6,12,30,31])
   seq.append((t*S,rng.choice([99,100,100,101,None]),rng.choice([1,2,3,7,9,10])))
  paths.append(seq)
 fixtures=[
  ([(0,100,100),(1,100,40),(7,100,100)],1,31,30,{}),
  ([(0,100,100),(1,100,40),(32,100,40)],0,32,30,{"unknown":1}),
  ([(0,100,100),(1,100,40),(30,100,80),(32,100,40)],0,32,30,{"unknown":1})
 ]
 n=arms=0;out=Counter()
 def check(path,left,right,gap,expected=None):
  p=list(f.events(path,gap*S));keys=[v[0] for v in p]
  actual=f.slice_counts(p,keys,left*S,right*S)
  exact=Counter(r for a,r in f.eq.parse(path,gap*S,right*S) if left*S<=a and a+f.AGE<right*S)
  assert exact==actual
  if expected is not None:assert exact==expected
  return actual
 for seq,l,b,g,ans in fixtures:
  check([(t*S,p,q) for t,p,q in seq],l,b,g,ans);n+=1
 for path in paths:
  for t in range(31,path[-1][0]//S+2):
   for age in (5,30):
    for w in (31,50):
     x=check(path,max(0,t-w),t,age)
     out.update(x);arms+=sum(x.values());n+=1
 return dict(comparisons=n,episode_counts_across_overlapping_test_windows=arms,terminal_outcomes=out,seed=1337,no_labels=True)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
