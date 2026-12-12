from itertools import product
from collections import Counter

def split(path, middle=False):
    a=path[0];out=[]
    for i,b in enumerate(path[1:], 1):
        sign=((sum(b)>sum(a))-(sum(b)<sum(a))) if middle else (b[0]>a[1])-(b[1]<a[0])
        if sign:
            out.append((i,sign,a,b));a=b
    return out

def signs(a,b):
    return {(y>x)-(y<x) for x,y in product(range(a[0],a[1]+1),range(b[0],b[1]+1))}

def main():
    intervals=[(a,b) for a in range(4) for b in range(a,4)]
    out=Counter()
    for p in product(intervals,repeat=4):
        for m in (False,True):
            e=split(p,m)
            out[m,"emissions"]+=len(e)
            out[m,"ambiguous"]+=sum(signs(a,b)!={s} for _,s,a,b in e)
            for k in (1,2,3):
                assert split(p[:k],m)==[x for x in e if x[0]<k]
    for a,b in product(intervals,repeat=2):
        s=signs(a,b)
        assert bool(split((a,b)))==(s in ({-1},{1}))
    gap=((0,0),(1,1),(2,2),(3,3))
    overlap=((0,0),(0,2),(1,3),(3,3))
    assert tuple(map(sum,gap))==tuple(map(sum,overlap))
    assert len(split(gap))==3 and len(split(overlap))==1
    print(len(intervals)**4,sorted(out.items()),'equal-mid paths',len(split(gap)),len(split(overlap)))
if __name__=='__main__':main()
