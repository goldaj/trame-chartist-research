from math import ceil
from scipy.stats import binom
def limit(n):
    k=int(binom.ppf(.95,n,.60))+1
    assert binom.sf(k-1,n,.60)<=.05+1e-12
    assert binom.sf(k-2,n,.60)>.05-1e-12
    return k
for p in (.60,.61,.62,.65):
    result=next(((n,limit(n),binom.sf(limit(n)-1,n,p)) for n in range(100,20001,100)
                 if binom.sf(limit(n)-1,n,p)>=.80),None)
    print(p, result, (ceil(result[0]/24) if result else None))
