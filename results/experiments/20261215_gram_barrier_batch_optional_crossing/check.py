from itertools import product
from collections import Counter
import json

alphabet=tuple(product((-1,0,1),repeat=2))
def exit(v):
    return int(v>=2)-int(v<=-2)
def possible(path):
    u=0;S={0}
    for a,b in path:
        end=u+a-b
        extra={exit(u+a) or exit(end),exit(u-b) or exit(end)}
        if 0 in S:S=(S-{0})|extra
        u=end
    return S
def witnesses(path):
    R={};closed=0;u=0
    for a,b in path:
        u+=a-b;closed=closed or exit(u)
    for choices in product((0,1),repeat=len(path)):
        pos=0;side=0
        for (a,b),order in zip(path,choices):
            for x in ((a,-b) if order==0 else (-b,a)):
                pos+=x;side=side or exit(pos)
        R[choices]=side
    return R,closed
example=((1,0),(1,1),(-1,1),(-1,0))
assert possible(example[:2])=={0,1}
assert possible(example)=={-1,1}
out={}
for n in (3,5):
    C=Counter()
    for path in product(alphabet,repeat=n):
        R,closed=witnesses(path)
        exact=possible(path)
        assert exact==set(R.values())
        fa=R[(0,)*n];fb=R[(1,)*n]
        C['cases']+=1
        C['certain_absence']+=exact=={0}
        C['certain_crossing']+=len(exact)==1 and 0 not in exact
        C['ambiguous']+=len(exact)>1
        C['ambiguity_includes_none']+=len(exact)>1 and 0 in exact
        C['two_sides_possible']+=-1 in exact and 1 in exact
        C['hierarchies_agree_but_ambiguous']+=len(exact)>1 and fa==fb
        C['hierarchies_agree_nonzero_but_ambiguous']+=len(exact)>1 and fa==fb!=0
        C['coarse_wrong_on_certified']+=len(exact)==1 and 0 not in exact and closed not in exact
        C['coarse_false_certainty']+=len(exact)>1 and closed!=0
    out[n]=dict(C)
print(json.dumps(out,indent=2))
