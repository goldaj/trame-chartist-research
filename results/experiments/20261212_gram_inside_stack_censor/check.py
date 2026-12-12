from itertools import product
from collections import defaultdict, Counter
A=((0,6),(1,5),(2,4),(1,4),(2,5),(3,6),(0,3))
def ancestor(r):
    for j in range(len(r)-1,0,-1):
        try_inner=r[j]
        prev=r[j-1]
        if not (prev[0]<try_inner[0] and try_inner[1]<prev[1]):
            return try_inner
    return r[0]
def code(val,p):return (val>p[1])-(val<p[0])
def main():
    c=Counter();groups=defaultdict(set)
    for r in product(A,repeat=6):
        x=ancestor(r);y=ancestor(r[-2:])
        assert x[0]<=y[0]<=y[1]<=x[1]
        for val in range(7):
            a=code(val,x);b=code(val,y)
            assert a==0 or a==b
            c['events']+=1
            if b:c['short exits']+=1
            if b and not a:c['dies']+=1
            groups[r[-2:],val].add(a)
    for k,v in c.items():print(k,v)
    short=[(r,p,v) for (r,p),v in groups.items() if code(p,ancestor(r))]
    amb=[(r,p,v) for r,p,v in short if len(v)>1]
    print('signatures',len(groups),'short-exit signatures',len(short),'uncertain',len(amb))
    for r,p,z in amb[:2]:print('witness',r,p,sorted(z))
if __name__=='__main__':main()
