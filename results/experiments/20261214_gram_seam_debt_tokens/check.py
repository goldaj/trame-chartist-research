from itertools import product
from collections import defaultdict, Counter
import json
sign=lambda v:(v>0)-(v<0)
def tok(s):
    debt=0
    for i,(b,g) in enumerate(s,1):
        debt+=g-b
        if abs(debt)>=4:
            return i,sign(debt)
    return 4,0
D=defaultdict(set); C=Counter(); flips=0; variants=0; same=0
P=list(product((-1,1),repeat=2))
for s in product(P,repeat=4):
    i,z=tok(s)
    C[(i,z)]+=1
    # Duration-matched histograms use the complete fixture only to make
    # an even stronger retrospective witness, never as token inputs.
    b,g=map(sum,zip(*s))
    D[(i,z!=0,b,g,b+g)].add(z)
    if z:
        same+=sign(s[0][1])==z
        for suff in product(P,repeat=4-i):
            variants+=1
            flips+=tok(s[:i]+suff)!=(i,z)
assert flips==0
print(json.dumps(dict(hist={str(k):v for k,v in sorted(C.items())},matched_cells=len(D),ambiguous=sum(len(k)>1 for k in D.values()),first_gap_correct=same,emitted=sum(v for (i,z),v in C.items() if z),suffix_checks=variants)))
