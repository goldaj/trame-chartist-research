"""When do reverse order and reverse sign select the same LZ78 reference?"""
from itertools import product
from collections import Counter
import json
from research.token_grammar.retroink_d1_885 import parse

def audit(alphabet,n=9):
    c=Counter()
    for word in product(alphabet,repeat=n):
        a=parse(word)[0]
        u,v=a[0,0],a[1,0]
        r,neg=u>0,v>0
        c["words"]+=1
        c["reverse_only"]+=r and not neg
        c["negate_only"]+=neg and not r
        c["both_events_at_distinct_positions"]+=r and neg and u!=v
        c["exactly_same_nonempty_front"]+=r and neg and all(a[0]==a[1])
        c["exactly_same_empty_front"]+=not r and not neg
        c["retrograde"]+=r
    return {k:int(v) for k,v in c.items()}

if __name__=="__main__":
    assert parse([-1,-1,0,0,0,-1])[0][0,0]>0
    assert parse([-1,-1,0,0,0,-1])[0][1,0]==0
    print(json.dumps({k:audit(a) for k,a in (("binary",(-1,1)),("ternary",(-1,0,1)))},sort_keys=True,indent=2))
