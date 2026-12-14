from itertools import product,combinations
from collections import Counter
import json

c=Counter(); ex=None
sgn=lambda x:(x>0)-(x<0)
for a in product(range(3),repeat=6):
 x=sorted(a,reverse=True)[2]
 hi=[i for i in range(6) if a[i]>x]
 tie=[i for i in range(6) if a[i]==x];k=3-len(hi)
 for y in product((-1,1),repeat=6):
  b=sum(y[i] for i in hi)
  q=sorted(y[i] for i in tie)
  low=b+sum(q[:k]);high=b+sum(q[len(q)-k:])
  options=[b+sum(y[i] for i in ids) for ids in combinations(tie,k)]
  assert (low,high)==(min(options),max(options))
  certain=sgn(low)==sgn(high)
  c['cases']+=1;c['tied_at_boundary']+=k<len(tie)
  c['uncertain']+=not certain
  first=sgn(b+sum(y[i] for i in tie[:k]));last=sgn(b+sum(y[i] for i in tie[-k:]))
  c['sign_diff_first_last']+=first!=last
  c['first_last_equal_but_ambiguous']+=first==last and not certain
  if first==last and not certain and ex is None:ex=dict(activity=a,signs=y,low=low,high=high,first_last=first)
print(json.dumps(dict(metrics=c,example=ex)))
