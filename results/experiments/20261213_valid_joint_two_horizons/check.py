from math import ceil, sqrt
from statistics import NormalDist

for a,b in [(0.8,0.8),(0.8,0.95),(0.9,0.9),(0.95,0.95)]:
    lo,mid,hi = max(0,a+b-1), a*b, min(a,b)
    assert lo <= mid <= hi
    print(*(f"{v:.1%}" for v in (a,b,lo,mid,hi)))

n=NormalDist().inv_cdf
p0,p1=0.60,0.62
for power in (0.8,0.9):
    N=ceil(((n(0.95)*sqrt(p0*(1-p0))+n(power)*sqrt(p1*(1-p1)))/(p1-p0))**2)
    print(power,N,N/24,N/365.25)
