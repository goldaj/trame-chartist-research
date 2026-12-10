"""Look for a local subsequence shortcut to the tableau-square event."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
import json
from research.token_grammar.youngsquare_h1_967 import tableaux

@lru_cache(maxsize=2401)
def pattern(w):
    return tableaux(w)[-1]==(2,2)

def clocks(w):
    s=tableaux(w)
    a=next((i for i,h in enumerate(s,1) if len(h)>1 and h[1]>=2),None)
    b=next((i+1 for i in range(3,len(w)) if any(pattern(tuple(w[j] for j in c+(i,)))
                                                 for c in combinations(range(i),3))),None)
    return a,b

def audit(words):
    c=Counter();examples={}
    for w in words:
        a,b=clocks(w)
        if a==b:k="neither" if a is None else "same"
        elif a is None:k="sub_only"
        elif b is None:k="table_only"
        elif a>b:k="sub_early"
        else:k="sub_late"
        c[k]+=1
        if k not in ("neither","same") and k not in examples:examples[k]=dict(word=w,table=a,sub=b)
    return dict(n=c.total(),counts=dict(c),examples=examples)

if __name__=="__main__":
    print(json.dumps({"ternary8":audit(product(range(3),repeat=8)),
                      "permutation7":audit(permutations(range(7)))},sort_keys=True,indent=2))
