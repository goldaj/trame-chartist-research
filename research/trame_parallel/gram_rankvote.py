"""Majority cycle as a causal boundary; a tied vote abstains."""
from collections import Counter
from itertools import permutations,combinations,product
import json

def edge(a,b):
    v=[(x>y)-(x<y) for x,y in zip(a,b)]
    return 1 if v.count(1)>=2 else -1 if v.count(-1)>=2 else 0
def boundary(rows):
    for k in range(2,len(rows)):
        for i,j in combinations(range(k),2):
            a,b,c=(rows[h] for h in (i,j,k))
            e=edge(a,b)
            if e and e==edge(b,c)==edge(c,a):return k+1
    return 0
def inversions(a,b):
    return sum((a[i]-a[j])*(b[i]-b[j])<0 for i,j in combinations(range(len(a)),2))
def cyclic(rows):
    # For fully ranked tournaments, process a source or find a cycle.
    left=list(rows)
    while left:
        k=next((k for k,a in enumerate(left)
                if not any(edge(b,a)>0 for j,b in enumerate(left) if j!=k)),None)
        if k is None:return True
        left.pop(k)
    return False
def main():
    demo=[(3,2,1),(1,3,2),(2,1,3)]
    assert boundary(demo)==boundary(demo+[(4,4,4)])==3
    assert boundary([(1,1,1)]*3)==0 and edge((0,0,9),(0,0,0))==0
    by={}; witness=None
    for n in range(3,6):
        base=tuple(range(n)); cnt=Counter();seen={}
        for p,q in product(permutations(base),repeat=2):
            rows=list(zip(base,p,q)); b=boundary(rows)
            assert bool(b)==cyclic(rows)
            sig=inversions(base,p),inversions(base,q),inversions(p,q)
            old=seen.setdefault(sig,(p,q,b))
            if witness is None and bool(b)!=bool(old[-1]):
                witness=dict(n=n,sig=sig,examples=[old,(p,q,b)])
            cnt[b]+=1
        by[n]=cnt
    assert witness
    print(json.dumps(dict(by_length=by,witness=witness),sort_keys=True,indent=2))
if __name__=="__main__":main()
