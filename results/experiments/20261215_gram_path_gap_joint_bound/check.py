from itertools import product,combinations
from collections import Counter
import json
pairs={k:[(a,b) for a,b in product((-1,0,1),repeat=2) if a+b==k] for k in range(-2,3)}
words=list(product((-1,0,1),repeat=8));M={}
def sgn(n):return (n>0)-(n<0)
for i,j in combinations(range(7),2):
    if j<i+2:continue
    hidden={i,i+1,j,j+1}
    cases={'alternate':{0,2,4,6},'whole':set(range(8)),
           'mixed':(set(range(8))-hidden)|{i,i+1,j}}
    for w in words:
        P,Q=pairs[w[i]+w[i+1]],pairs[w[j]+w[j+1]]
        BP=[tuple({v[k] for v in U}) for U in (P,Q) for k in (0,1)]
        for label,S in cases.items():
            B=sum(w[k] for k in S-hidden)
            z=[k in S for k in (i,i+1,j,j+1)]
            def tot(u):return B+sum(a for a,b in zip(u,z) if b)
            joint={sgn(tot(a+b)) for a in P for b in Q}
            marginal={sgn(tot(u)) for u in product(*BP)}
            assert joint<=marginal and sgn(sum(w[k] for k in S)) in joint
            M.setdefault(label,Counter()).update(total=1,joint=int(len(joint)==1),marginal=int(len(marginal)==1),
              extra_joint=int(len(joint)==1 and len(marginal)>1),
              zero_fill_unjustified=int(joint!={sgn(B)}),
              zero_fill_incorrect_realized=int(sgn(sum(w[k] for k in S))!=sgn(B)))
assert M['whole']['joint']==M['whole']['total'] and M['alternate']['extra_joint']==0
print(json.dumps(M,indent=2))
