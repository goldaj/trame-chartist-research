from itertools import product,pairwise
from collections import Counter,defaultdict
import json

def parse(w):
    f=0; first=0
    for k,(a,b) in enumerate(pairwise(w),2):
        f+=(0,1,-1)[(b-a)%3]
        if b==w[0]:
            assert f%3==0
            first=first or k
            if f:return k,int(f>0)*2-1,first
    return 0,0,first
def boundary(w):
    base=w[0];leave=None;prev=base;r=0
    for i,c in enumerate(w[1:],2):
        if c==base:
            if leave is not None and leave!=prev:return i,(0,1,-1)[(base-prev)%3],r or i
            leave=None;r=r or i
        elif leave is None:leave=c
        prev=c
    return 0,0,r
def und(w):return Counter(tuple(sorted((a,b))) for a,b in pairwise(w))
def main():
    out={}
    for n in (8,10):
        c=Counter()
        for w in product(range(3),repeat=n):
            d,s,r=parse(w);assert boundary(w)==(d,s,r)
            c["words"]+=1
            if not d:continue
            u=w[:d];c["closes"]+=1
            assert s==(0,1,-1)[(u[-1]-u[-2])%3]
            assert sum((0,1,-1)[(b-a)%3] for a,b in pairwise(u))==3*s
            j=max(i for i in range(d-1) if u[i]==u[0])
            z=u[:j+1]+tuple(reversed(u[j+1:-1]))+u[-1:]
            assert Counter(u)==Counter(z) and und(u)==und(z)
            assert parse(z)[:2]==(d,-s)
        out[n]=dict(c)
    print(json.dumps(out,indent=2))
if __name__=="__main__":main()
