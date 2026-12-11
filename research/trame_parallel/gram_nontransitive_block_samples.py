from math import factorial, prod
from collections import Counter
from itertools import combinations_with_replacement

def margin(a,b):
    return sum((x>y)-(x<y) for x in a for y in b)

def weighted(m,n):
    g=list(combinations_with_replacement(range(m),n))
    k=[factorial(n)//prod(factorial(c) for c in Counter(a).values()) for a in g]
    u=[[margin(a,b) for b in g] for a in g]
    cases=mass=0
    for i in range(len(g)):
        for j in range(len(g)):
            if u[i][j]<=0:
                continue
            for z in range(len(g)):
                if u[j][z]>0 and u[z][i]>0:
                    cases+=2
                    mass+=2*k[i]*k[j]*k[z]
    return cases,mass

def run():
    assert [margin((0,0,3,3),(0,2,2,2)),margin((0,2,2,2),(1,1,1,3)),margin((1,1,1,3),(0,0,3,3))]==[2,2,2]
    out={(m,n):weighted(m,n) for m in (4,5,6) for n in (2,3,4)}
    assert out[4,3]==(0,0) and out[4,4]==(6,576)
    assert out[5,3]==(36,1350) and out[6,3]==(312,13824)
    return out

if __name__=="__main__":
    print(run())
