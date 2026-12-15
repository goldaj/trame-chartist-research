from itertools import product
from collections import Counter
import json
def calc(X,k,naive=False):
    a=set(X[0]);e=set();checks=0
    for t,J in enumerate(X[1:],2):
        stay=set();orig=set(X[0]) if naive and a else a
        for s in orig:
            for x in J:
                checks+=1
                d=x-s
                if abs(d)>=k:e.add((t,1 if d>0 else -1))
                else:stay.add(s)
        a=stay
    if a:e.add((0,0))
    return e,checks
def first(x,k):
    for i,z in enumerate(x,1):
        a=z-x[0]
        if abs(a)>=k:return i,1 if a>0 else -1
    return 0,0
O=Counter();E={}
for q in product((0,1,2),repeat=6):
    X=[(3*a-1,3*a,3*a+1) for a in q]
    for limit in (2,4):
        for case in ('plain','gap'):
            Z=X.copy()
            if case=='gap':Z[2]=tuple(range(7))
            for n in range(1,7):
                J=Z[:n]
                Y,s=calc(J,limit);Y0={first(x,limit) for x in product(*J)}
                assert Y==Y0
                k=f'{limit}_{case}'
                O[k+'_queries']+=1
                O[k+'_checks']+=s
                b=1
                for d in J:b*=len(d)
                O[k+'_full_paths']+=b
                if n==6:
                    N,_=calc(J,limit,True)
                    if N!=Y:
                        O[k+'_naive_errors']+=1
                        E.setdefault(k,dict(word=q,correct=sorted(Y),naive=sorted(N)))
assert E
print(json.dumps(dict(words=3**6,counts=dict(O),examples=E),indent=2))
