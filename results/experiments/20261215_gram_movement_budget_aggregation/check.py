from itertools import product
from collections import Counter
import json
def count(a,carry):
    k=v=0
    for i in a:
        v+=i
        if v>=3:
            if carry:q,v=divmod(v,3);k+=q
            else:k+=1;v=0
    return k,v
C={k:Counter() for k in ('carry_abs_coarse','carry_net_coarse','reset_fine','reset_abs_coarse','reset_net_coarse')}
for w in product(range(-2,3),repeat=6):
    fine=list(map(abs,w));abs_coarse=[sum(fine[i:i+2]) for i in (0,2,4)]
    net_coarse=[abs(sum(w[i:i+2])) for i in (0,2,4)]
    expected=divmod(sum(fine),3)
    assert count(fine,True)==count(abs_coarse,True)==expected
    for label,a,carry in [('carry_abs_coarse',abs_coarse,True),('carry_net_coarse',net_coarse,True),('reset_fine',fine,False),('reset_abs_coarse',abs_coarse,False),('reset_net_coarse',net_coarse,False)]:
        k,v=count(a,carry);z,r=expected
        assert k<=z
        C[label].update(n=1,same_count=int(k==z),same_count_remainder=int((k,v)==expected),undercount=int(k<z),boundaries_lost=z-k)
assert sum([2,-2])==sum([0,0]) and count((2,2),True)!=count((0,0),True)
print(json.dumps(C,indent=2))
