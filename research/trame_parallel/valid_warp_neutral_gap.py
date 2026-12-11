from collections import Counter
from itertools import product
from research.trame_parallel.gram_warp_displacement_tie import cut

def paths(n,i=0,j=0):
    if i==j==n-1:
        yield ((i,j),),0
    for a,b,p in ((1,1,0),(1,0,1),(0,1,1)):
        if i+a<n and j+b<n:
            for tail,c in paths(n,i+a,j+b):
                yield ((i,j),)+tail,c+p

def run():
    tables={n:list(paths(n)) for n in (3,4)}
    assert [len(tables[n]) for n in (3,4)]==[13,63]
    h=Counter()
    for w in product(range(4),repeat=8):
        k,c,lo,hi,_=cut(w)
        if not k:
            continue
        n=k//2
        q=[(p+2*sum(abs(w[i]-w[n+j]) for i,j in path),sum(i-j for i,j in path)) for path,p in tables[n]]
        best=min(x[0] for x in q)
        scores={v for a,v in q if a==best}
        assert best==c and min(scores)==lo and max(scores)==hi and 0 not in scores
        h[len(scores)]+=1
    assert h=={2:622,3:256,4:64}
    return h

if __name__=="__main__":
    print(run())
