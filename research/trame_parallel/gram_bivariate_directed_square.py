"""First directed square in two causal binary return streams."""
import json
from itertools import product
from collections import Counter
R=(0,1,3,2)
def first_square(states):
    need={tuple((R[(j+i)%4] for i in range(5))):1 for j in range(4)}
    need.update({k[::-1]:-1 for k in tuple(need)})
    run=[]
    for i,x in enumerate(states):
        if x is None:
            run=[];continue
        if not run or run[-1]!=x:
            run=(run+[x])[-5:]
            if tuple(run) in need:return i+1,need[tuple(run)],run[0]
    return 0,0,None
def fixture():
    # Identical vertex occupancy and undirected transitions; direction separates only with ordered edges.
    a=(0,1,3,2,0);b=(0,2,3,1,0)
    und=lambda seq:Counter(tuple(sorted(edge)) for edge in zip(seq,seq[1:]))
    assert Counter(a)==Counter(b) and und(a)==und(b)
    assert first_square(a)==(5,1,0) and first_square(b)==(5,-1,0)
    assert first_square(a+(None,3,1,0))==first_square(a)
    assert first_square(a[:3]+(None,)+a[3:])==(0,0,None)
    for k in range(4):
        rot=R[k:]+R[:k];z=rot+rot[:1]
        assert first_square(z)==(5,1,rot[0])
    for p in (a,b):
        swap=tuple((x%2)*2+(x//2) for x in p)
        assert first_square(swap)==(5,-first_square(p)[1],swap[0])
    paths=list(product(range(4),repeat=7))
    n=sum(first_square(x)[0]>0 for x in paths)
    return dict(binary_path_count=len(paths),closure_count=n,clock=True,orientation=True,unordered_witness=True,broken_missing=True)
if __name__=="__main__":print(json.dumps(fixture(),sort_keys=True,indent=2))
