from itertools import product
from collections import Counter,defaultdict
import json

sgn=lambda d:(d>0)-(d<0)
def token(p):
 a,b=max(p),min(p)
 if a==b:return 'flat',0,0
 hi=[i for i,v in enumerate(p) if v==a];lo=[i for i,v in enumerate(p) if v==b]
 S={sgn(x-y) for x,y in product(hi,lo)}
 q=next(iter(S)) if len(S)==1 else 'ambiguous'
 assert q==(-1 if hi[-1]<lo[0] else 1 if lo[-1]<hi[0] else 'ambiguous')
 return q,sgn(hi[0]-lo[0]),sgn(hi[-1]-lo[-1])
C=Counter(); buckets=defaultdict(dict)
for p in product(range(-1,2),repeat=6):
 x,a,b=token(p);C['paths']+=1
 if x=='flat':C['flat']+=1;continue
 C['certified']+=x in (-1,1);C['ambiguous']+=x=='ambiguous'
 C['first_vs_last_disagree']+=a!=b
 C['both_agree_but_ambiguous']+=a==b and x=='ambiguous'
 other=-x if isinstance(x,int) else x
 assert token(p[::-1])[0]==other and token(tuple(-v for v in p))[0]==other
 key=(p[0],p[-1],tuple(sorted(p)),a)
 buckets[key].setdefault(x,p)
matches=[b for b in buckets.values() if 'ambiguous' in b and (-1 in b or 1 in b)]
print(json.dumps(dict(metrics=C,counterexample=matches[0],distinct_buckets_with_collision=len(matches))))
