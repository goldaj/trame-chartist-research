# Contrôle exact : le rang du désaccord seul est un alias du compte
from itertools import product
for l in (0,1):
    for d in product(range(8),repeat=3):
        s=[1-l if v>0 else l for v in d]
        w=[2+2*sum(v<z for v in d)+sum(v==z for v in d)-1 for z in d]
        c=sum(s)
        assert sum(a*b for a,b in zip(s,w))==([0,6,10,12] if l==0 else [0,2,6,12])[c]
print("1024 cas exacts")
