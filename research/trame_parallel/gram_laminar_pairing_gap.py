"""Trigger when laminar pairing falls behind an unconstrained pairing."""
import itertools,json
from functools import lru_cache

@lru_cache(None)
def planar(w, typed=True):
    if not w:return 0
    best=planar(w[1:],typed)
    if w[0]>=2:
        for i in range(1,len(w)):
            if w[i]<2 and (not typed or w[0]+w[i]==3):
                best=max(best,1+planar(w[1:i],typed)+planar(w[i+1:],typed))
    return best

def greedy(w, typed=True):
    b=[0,0];count=0
    for x in w:
        if x>=2:b[x-2 if typed else 0]+=1
        else:
            i=1-x if typed else 0
            if b[i]>0:b[i]-=1;count+=1
    return count

def event(w,typed=True):
    for n in range(4,len(w)+1):
        a,b=greedy(w[:n],typed),planar(w[:n],typed)
        if a>b:return n,a,b
    return 0,0,0

def run():
    f=[0]*9;u=f.copy();literal=f.copy();hist={};ex=None;t0=t1=0
    for w in itertools.product(range(4),repeat=8):
        out=event(w);n=out[0];f[n]+=1;u[event(w,False)[0]]+=1
        l=next((i for i in range(4,9) if tuple(w[i-4:i]) in ((2,3,1,0),(3,2,0,1))),0);literal[l]+=1
        sig=tuple(sorted(w))
        if n>0:
            t0+=not l;t1+=bool(l and l!=n)
            if ex is None and sig in hist:ex=dict(w=w,contrast=hist[sig],event=out,literal=l)
        else:hist[sig]=w
    print(json.dumps(dict(planar_gap=f,untyped_gap=u,literal_only=literal,gap_without_literal=t0,both_different_cut=t1,example=ex),sort_keys=True,indent=2))
if __name__=="__main__":run()
