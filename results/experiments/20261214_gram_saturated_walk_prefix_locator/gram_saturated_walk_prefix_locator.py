from gram_saturated_walk_composition import token,merge,apply,clip
from itertools import product,combinations
import json

def build(w):
    n=len(w);T=[None]*(2*n)
    for i,x in enumerate(w):T[n+i]=token((x,))
    for i in range(n-1,0,-1):T[i]=merge(T[2*i],T[2*i+1])
    return T
def locate(T,a,b):
    if apply(T[1],a)!=apply(T[1],b):return None,1
    n=len(T)//2;i=1;q=1
    while i<n:
        left=2*i;l=apply(T[left],a);u=apply(T[left],b);q+=1
        if l==u:i=left
        else:i=left+1;a,b=l,u
    return i-n+1,q
def direct(w,a,b):
    for i,x in enumerate(w,1):
        a,b=clip(a+x),clip(b+x)
        if a==b:return i
    return None

def main():
    n=hits=queries=0;worst=0
    for w in product((-1,0,1),repeat=8):
        T=build(w)
        for a,b in combinations(range(5),2):
            h,c=locate(T,a,b)
            assert h==direct(w,a,b)
            n+=1;hits+=h is not None;queries+=c;worst=max(worst,c)
    return dict(cases=n,has_reset=hits,max_maps=worst,mean_maps=queries/n,nodes_per_8_leaves=15)
if __name__=='__main__':print(json.dumps(main(),indent=2))
