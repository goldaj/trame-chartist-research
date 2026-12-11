"""First prefix whose two anchored coarse readings disagree, with common raw prefix."""
from itertools import product
import json
from collections import Counter
def sign(x):return (x>0)-(x<0)
def token(values):
    if any(v is None for v in values):raise ValueError("split at missing data before scanning")
    for end in range(6,len(values)+1,2):
        x=values[:end]
        a=[sum(x[k:k+2]) for k in range(0,end,2)]
        # Keep the SAME support, anchor shifted: singletons are observed, not padded.
        b=[x[0]]+[sum(x[k:k+2]) for k in range(1,end-1,2)]+[x[-1]]
        va,vb=sign(sum(map(sign,a))),sign(sum(map(sign,b)))
        if va*vb<0:return end,va,vb
    return 0,0,0
def fixture():
    # Exhaustive finite catalogue; witnesses share all individual move counts and total return.
    paths=list(product((-1,0,1),repeat=8)); saved={};collision=None;count=0
    for x in paths:
        t=token(x)
        assert t==token(tuple(2*v for v in x))
        inv=token(tuple(-v for v in x))
        assert inv==(t[0],-t[1],-t[2])
        if t[0]:
            count+=1
            for z in (-1,0,1):assert token(x[:t[0]]+(z,z))==t
        m=tuple(Counter(x)[z] for z in (-1,0,1))
        if m not in saved:saved[m]=(x,t)
        elif saved[m][1][0]!=t[0] and collision is None:collision=(saved[m],(x,t))
    assert collision is not None
    return dict(words=len(paths),closure_count=count,collision=collision,positive_scale=True,sign_equivariant=True,causal_prefix=True)
if __name__=="__main__":print(json.dumps(fixture(),sort_keys=True,indent=2))
