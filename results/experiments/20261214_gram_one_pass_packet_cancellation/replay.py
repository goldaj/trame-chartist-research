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
def costed(k):
    out=[]
    for T in tables(tuple(range(k))):
        byClose=sorted(T,key=lambda s:s[1])
        used=set();cost=0
        for i,j in byClose:
            gap=sum(x not in used for x in range(i+1,j))
            if gap>1 or (cost:=cost+gap)>1:break
            used.update((i,j))
        else:out.append((cost,T))
    return out

@lru_cache(None)
def exact(w):
    best=2
    for g,T in costed(len(w)):
        if g<best and all(w[i]==-w[j] for i,j in T):best=g
    return best

def main():
    c=Counter();n=Counter();G={};ex=None
    for w in product(A,repeat=8):
        s,p,i=scan(w)
        vals=[(k,exact(w[:k])) for k in (2,4,6,8)]
        assert s==next((k for k,g in vals if g==0),0)
        assert p==next((k for k,g in vals if g<=1),0)
        assert not s or 0<i<=p<=s
        assert not p or 0<i<=p
        c["words"]+=1
        for z,k in zip((s,p,i),("stack","one_pass","inventory")):c[k+"_close"]+=bool(z)
        c["one_pass_only"]+=bool(p and not s)
        c["earlier_than_stack"]+=bool(s and 0<p<s)
        c["later_or_absent_than_inventory"]+=bool(i and (p>i or p==0))
        if p:n[p]+=1
        k=(tuple(w.count(a) for a in A),w[0],w[-1],i)
        g=G.setdefault(k,{})
        g.setdefault(bool(p),w)
        if len(g)==2 and ex is None:ex=[k,g[True],g[False],scan(g[True]),scan(g[False])]
    c["same_inventory_duration_diff_presence_groups"]=sum(len(g)>1 for g in G.values())
    print(json.dumps(dict(metrics=c,duration=n,example=ex),indent=2))
if __name__=="__main__":main()
