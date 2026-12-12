from fractions import Fraction as F
from statistics import median

def summary(edge,common):
    total=[x*y for x,y in zip(edge,common,strict=True)]
    return median(edge),median(total)

def reconstruct(edge,total):
    return median([y/x for x,y in zip(edge,total,strict=True)])

a=F(51,50);b=F(26,25)
A=((a,a,a),(b,b,b))
B=((b,a,a),(a,b,a))
obs1=(summary(*A),summary(*B))
obs2=(summary(*B),summary(*A))
assert obs1==obs2==((a,a*b),(a,a*b))
def common(p):
    edge,c=p
    return reconstruct(edge,[x*y for x,y in zip(edge,c,strict=True)])
assert common(B)-common(A)==-F(1,50)
assert common(A)-common(B)==F(1,50)
assert obs1[1][1]/obs1[1][0]==obs1[0][1]/obs1[0][0]
assert common(A)==b and common(B)==a
print("5 checks passed; same aggregate, -200 or +200 bp on overlap")
