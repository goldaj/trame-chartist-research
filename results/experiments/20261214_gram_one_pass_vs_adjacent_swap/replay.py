from itertools import product
from functools import lru_cache
from collections import Counter
import json
A=(-2,-1,1,2)

def scan(w):
    S={((),0)}; clocks=[0,0,0];K=Counter()
    for i,x in enumerate(w,1):
        U=set()
        for a,b in S:
            U.add((a+(x,),b))
            if a and a[-1]==-x: U.add((a[:-1],b))
            if b==0 and len(a)>=2 and a[-2]==-x:U.add((a[:-2]+a[-1:],1))
        S=U;K[x]+=1
        for j in (0,1):
            if not clocks[j] and any(not a and b<=j for a,b in S):clocks[j]=i
        if not clocks[2] and all(K[z]==K[-z] for z in (1,2)):clocks[2]=i
        assert ((),0) not in S or (K[1]==K[-1] and K[2]==K[-2])
        assert ((),1) not in S or (K[1]==K[-1] and K[2]==K[-2])
    return clocks

@lru_cache(None)
def tables(I):
    if not I:return ((),)
    if len(I)%2:return ()
    i=I[0];ans=[]
    for j in I[1:]:
        for o in tables(tuple(k for k in I[1:] if k!=j)):
            ans.append(((i,j),)+o)
    return tuple(ans)

@lru_cache(None)
def cross(k):
    out=[]
    for T in tables(tuple(range(k))):
        cost=sum(a<c<b<d or c<a<d<b for i,(a,b) in enumerate(T) for c,d in T[i+1:])
        if cost<=1:out.append(T)
    return out

@lru_cache(None)
def strict(w):
    s=[]
    for x in w:
        if s and s[-1]==-x:s.pop()
        else:s.append(x)
    return not s

def main():
    count=Counter(); ex=None; by=Counter()
    for w in product(A,repeat=8):
        s,p,i=scan(w);q=0
        for k in (2,4,6,8):
            u=w[:k]
            assert bool(strict(u))==any(all(u[i]==-u[j] for i,j in T) for T in tables(tuple(range(k))) if all(not(a<c<b<d or c<a<d<b) for z,(a,b) in enumerate(T) for c,d in T[z+1:]))
            if strict(u) or any(strict(u[:j]+(u[j+1],u[j])+u[j+2:]) for j in range(k-1)):
                q=k;break
        v=next((k for k in (2,4,6,8) if any(all(w[i]==-w[j] for i,j in T) for T in cross(k))),0)
        assert v==p
        count["words"]+=1;count["swap_close"]+=bool(q)
        count["bypass_close"]+=bool(p);count["inventory_close"]+=bool(i)
        if p!=q:
            count["diff"]+=1
            if p and not q:count["bypass_only"]+=1
            elif q and not p:count["swap_only"]+=1
            elif p<q:count["bypass_earlier"]+=1
            else:count["swap_earlier"]+=1
            k=min(x for x in (p,q) if x);by[k]+=1
            if ex is None or k<ex["prefix_len"]:ex={"prefix_len":k,"word":w,"strict":s,"bypass":p,"swap":q,"inventory":i}
    print(json.dumps(dict(metrics=count,by=by,example=ex),indent=2))
if __name__=="__main__":main()
