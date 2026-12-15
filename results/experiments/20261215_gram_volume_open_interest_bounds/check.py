from collections import defaultdict,Counter
import json
A=defaultdict(set)
for v in range(51):
    for o in range(v+1):
        for c in range(v-o+1):
            m=v-o-c
            A[v,o-c].add((o,c,m))
C=Counter();r=[]
for v in range(51):
    for d in range(-v,v+1):
        lo=max(0,-d);hi=(v-d)//2
        B={(d+c,c,v-d-2*c) for c in range(lo,hi+1)}
        assert A[v,d]==B
        assert set(z[2]%2 for z in B)=={(v-d)%2}
        assert min(z[0]+z[1] for z in B)==abs(d)
        assert max(z[0]+z[1] for z in B)==v-(v-d)%2
        assert len(B)==(v-abs(d))//2+1
        C.update(conditions=1,unique=int(len(B)==1),ambiguous=int(len(B)>1),
                 zero_net=int(d==0),zero_net_unique=int(d==0 and len(B)==1))
        if v==50 and d in (0,10,49,50):
            r.append(dict(volume=v,d=d,possibilities=len(B),min_double=abs(d),max_double=v-(v-d)%2))
assert A[10,0]>={(0,0,10),(5,5,0)}
assert len(A)==(51**2)
print(json.dumps(dict(metrics=C,cases_v50=r,compositions=sum(map(len,A.values()))),indent=2))
