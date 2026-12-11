from collections import Counter
from itertools import product

T=((0,1,-2,-2),(-1,0,1,-2),(2,-1,0,1),(2,2,-1,0))

def run():
    c=Counter()
    for w in product(range(4),repeat=8):
        for n in (6,8):
            deg=[0]*4
            edge=list(zip(w[:n:2],w[1:n:2]))
            for a,b in edge:
                deg[a]+=1
                deg[b]-=1
            if any(deg):
                continue
            assert not sum(b*b-a*a for a,b in edge)
            v=[T[a][b] for a,b in edge]
            s=sum(v)
            if not s or any((s-x)*s<=0 for x in v):
                continue
            k=(n,len(set(w[:n])),sum(a!=b for a,b in edge),not any(x*s<0 for x in v))
            c[k]+=1
            break
    assert dict(c)=={(6,3,3,True):384,(8,3,3,True):216,(8,4,3,True):72,(8,4,4,True):48,(8,4,4,False):48}
    return c

if __name__=="__main__":
    print(run())
