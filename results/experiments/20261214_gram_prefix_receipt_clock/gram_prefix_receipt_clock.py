from itertools import product
from collections import Counter
import json
from gram_typed_neutral_stutter import emit
def run():
    totals=Counter();extra=Counter();late=Counter();fixture=None
    for z in product('UDF',repeat=7):
        a=emit(z)
        if not a:continue
        k=a[0][2]
        totals['words_with_cut']+=1
        for d in product(range(3),repeat=7):
            r=[i+x for i,x in enumerate(d)]
            pred=max(r[:k+1])
            seen=None
            for t in range(9):
                u=0
                while u<len(r) and r[u]<=t:u+=1
                found=emit(z[:u])
                if found:
                    assert found[0]==a[0];seen=t;break
            assert seen==pred and k<=r[k]<=seen<=k+2
            extra[seen-r[k]]+=1;late[seen-k]+=1
            if fixture is None and seen>r[k]:fixture=dict(word=''.join(z),delays=d,boundary=k+1,last_received=r[k]+1,prefix_received=seen+1)
            totals['cases']+=1
    return dict(counts=totals,extra_after_last_receipt=dict(extra),delay_after_market=late,fixture=fixture)
if __name__=='__main__':print(json.dumps(run(),indent=2))
