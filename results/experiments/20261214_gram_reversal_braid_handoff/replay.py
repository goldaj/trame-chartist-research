from itertools import product,combinations
from collections import Counter,defaultdict
import json
P=(1,-1,1); N=(-1,1,-1)

def scan(w):
    states={(0,0)}
    for k,x in enumerate(w,1):
        extra=set()
        for i,j in states:
            if i<3 and x==P[i]:extra.add((i+1,j))
            if j<3 and x==N[j]:extra.add((i,j+1))
        states |= extra
        if (3,3) in states:return k
    return 0

def quotient(w):
    old=0; blocks=[]
    for i,x in enumerate(w,1):
        if not x:continue
        if x!=old:blocks.append(1);old=x
        else:blocks[-1]=2
        n=len(blocks)
        if n>=6 or n==5 and max(blocks[1],blocks[3])==2 or n==4 and min(blocks[1],blocks[2])==2:
            return i,n
    return 0,len(blocks)

from itertools import combinations,groupby
from functools import lru_cache

@lru_cache(None)
def details(w):
    I=[[],[]]
    for q in combinations(range(len(w)),3):
        m=tuple(w[i] for i in q)
        if m not in (P,N):continue
        I[m==N].append((q,sum(1<<j for j in q)))
    k=len(w); a,b=k,6; n=0; mandatory=(1<<k)-1
    for (p,i),(q,j) in product(*I):
        if i&j:continue
        assert max(p[-1],q[-1])==k-1
        mandatory &= (i|j)
        a=min(a,k-min(p[0],q[0]))
        z=sorted(p+q)
        s=sum(bool(i&(1<<x))!=bool(i&(1<<y)) for x,y in zip(z,z[1:]))
        b=min(b,s);n+=1
    assert n>0 and mandatory&(1<<(k-1))
    return a,b,n,mandatory.bit_count()

def main():
    count=Counter(); step=Counter(); G={}; exS=exN=None
    for w in product((-1,0,1),repeat=10):
        count["words"]+=1
        t,_=quotient(w)
        if not t:continue
        z=w[:t];V=[x for x in z if x];run=tuple(min(2,len(list(v))) for _,v in groupby(V))
        span,sw,n,f=details(z);key=(t,V[0],V.count(-1),V.count(1),run,span,f)
        count["closes"]+=1; step[sw]+=1
        by=G.setdefault(key,{})
        by.setdefault((sw,n),z)
    for k,m in G.items():
        switches={s for s,n in m}; nums={n for s,n in m}
        if len(switches)>1:
            count["groups_switch_varies"]+=1
            if exS is None:exS=[k,[(v,m[v]) for v in m][:6]]
        if len(nums)>1:
            count["groups_pair_count_varies"]+=1
            if exN is None:exN=[k,[(v,m[v]) for v in m][:6]]
    count["groups_total"]=len(G)
    print(json.dumps(dict(metrics=count,minimum_switches=step,example_switch=exS,example_pairs=exN),indent=2))
if __name__=="__main__":main()
