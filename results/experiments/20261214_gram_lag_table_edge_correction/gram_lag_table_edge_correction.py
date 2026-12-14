from itertools import product
from collections import Counter
import json

def det(v):
    cnt=[0,0,0,0]
    for a,b in v:cnt[2*a+b]+=1
    return cnt[0]*cnt[3]-cnt[1]*cnt[2]

def check(word):
    A=[x//2 for x in word];B=[x%2 for x in word];cut=None;area=None;eq=0
    for h in range(5,9):
        a,b=A[:h],B[:h];m=h-1
        f=list(zip(a[:-1],b[1:]));g=list(zip(a[1:],b[:-1]))
        D=det(f)-det(g);W=sum(x*y for x,y in f)-sum(x*y for x,y in g)
        E=sum(a[:-1])*sum(b[1:])-sum(a[1:])*sum(b[:-1])
        assert D==m*W-E
        assert D==det([(b,a) for a,b in f])-det([(b,a) for a,b in g])
        # Swapping stream roles reverses which vector is advanced.
        assert D==-(det(zip(b[:-1],a[1:]))-det(zip(b[1:],a[:-1])))
        if a[0]==a[-1] and b[0]==b[-1]:
            assert E==0 and (abs(D)>=m)==(abs(W)>=1)
            eq+=1
        if cut is None and abs(D)>=m:cut=(h,1 if D>0 else -1)
        if area is None and abs(W)>=1:area=(h,1 if W>0 else -1)
    return cut,area,eq
def run():
    out=Counter();sample=None
    for word in product(range(4),repeat=8):
        out['words']+=1
        a,b,e=check(word)
        out['equal_boundary_prefixes']+=e
        out['det_cut']+=a is not None
        out['area_cut']+=b is not None
        if a!=b:
            out['changed']+=1
            if sample is None:sample=dict(word=word,det_cut=a,area_cut=b)
    return dict(counts=out,fixture=sample)
if __name__=='__main__':print(json.dumps(run(),indent=2))
