from collections import Counter
from itertools import product
from fractions import Fraction
import json
words=list(product((-1,0,1),repeat=8))
n=len(words)
def good(w):
    return min(w.count(1),w.count(-1))>=2
first=Counter(next((i for i in range(1,9) if good(w[:i])),0) for w in words)
bad={i:sum(not good(w[:i]) for w in words) for i in range(1,9)}
hist={i:first[i] for i in range(9)}
assert hist=={0:2487,1:0,2:0,3:0,4:486,5:864,6:990,7:936,8:798}
indep_bad=sum(first[i]*bad[i] for i in range(1,9))
closed=(n-first[0])*n
coincident=sum(first[i]**2 for i in range(1,9))
print(json.dumps(dict(hist=hist,bad_closed_witness=str(Fraction(indep_bad,closed)),same_time_given_candidate_closed=str(Fraction(coincident,closed))),sort_keys=True))
