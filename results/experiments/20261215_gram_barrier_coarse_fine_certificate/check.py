from itertools import product,accumulate
from collections import defaultdict
import json

def candle(p):
    n=p[0];L=min(p);H=max(p)
    return (L-n,H-n,p[-1]-n)
def sign(x):
    return int(x>0)-int(x<0)
def features(p):
    g=candle(p);L=min(p);H=max(p)
    h=sign(p.index(H)-p.index(L))
    m=sign(p[2]-p[0])
    f=candle(p[:3])+candle(p[2:])
    return (g,h,m,f)
def outcome(p,b):
    s=[sign(x-p[0]) for x in p if abs(x-p[0])>=b]
    return (s[0] if s else 0,int(-1 in s and 1 in s))
x=(0,-1,1,-2,0);y=(0,1,-1,1,0)
assert outcome(x,1)[0]!=outcome(y,1)[0]
assert features(tuple(u+7 for u in x))==features(x)
S=[]
for r in product(range(-2,3),repeat=4):
    p=(0,*accumulate(r));S.append((p,features(p)))
arms=("ohlc","order","middle","both","halves")
# One count at indices 0..5 for ±2 and 6..11 for ±3: first side and cross-both indicator.
C={k:defaultdict(lambda:[0]*12) for k in arms}
samples={}
for p,(g,h,m,f) in S:
    for q,(G,H,M,F) in S:
        full=p+tuple(p[-1]+x for x in q[1:])
        u,v=[outcome(full,b) for b in (2,3)]
        i,j=(u[0]+1)*2+u[1],6+(v[0]+1)*2+v[1]
        keys=(g+G,(g,G,h,H),(g,G,m,M),(g,G,h,H,m,M),f+F)
        for k,w in zip(arms,keys):
            a=C[k][w];a[i]+=1;a[j]+=1
        key=keys[1]
        if len(samples)==0 or "collision" not in samples:
            if key not in samples:samples[key]=u[0]
            elif samples[key]!=u[0]:samples["collision"]=True
u=(0,-2,0,2,0,-2,-3);v=(0,0,0,2,0,-2,-3)
assert features(u)[:2]==features(v)[:2] and outcome(u,2)[0]!=outcome(v,2)[0]
res={}
for k,D in C.items():
    results=[]
    for i in (0,6):
        cert=amb=cert_both=raw_both=0
        for counts in D.values():
            a=counts[i:i+6];different=sum(a[j]+a[j+1]>0 for j in (0,2,4))
            both=sum(a[1::2]);raw_both+=both
            if different==1:cert+=sum(a);cert_both+=both
            elif different>1:amb+=1
        results.append(dict(certified=cert,certified_dual=cert_both,dual_total=raw_both,ambiguous=amb))
    res[k]=results
print(json.dumps(dict(n=len(S)**2,barriers=[2,3],collision_barrier_2_main=bool(samples.get("collision")),scores=res),indent=2))
