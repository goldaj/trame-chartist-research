from itertools import product,combinations_with_replacement
from functools import lru_cache
from collections import Counter
import json

def choices(A,B,i,j):
    if i<len(A) and (j==len(B) or A[i][0]<=B[j][0]):yield 0
    if j<len(B) and (i==len(A) or B[j][0]<=A[i][0]):yield 1

def pathscore(A,B,w):
    i=j=s=0
    for v in w:
        if v==0:
            s-=A[i][1]*sum(x[1] for x in B[:j]);i+=1
        else:
            s+=B[j][1]*sum(x[1] for x in A[:i]);j+=1
    assert (i,j)==(len(A),len(B))
    return s

def exact(A,B):
    @lru_cache(None)
    def f(i,j):
        if i==len(A) and j==len(B):return 0,0
        q=[]
        for v in choices(A,B,i,j):
            if v==0:
                x=-A[i][1]*sum(x[1] for x in B[:j]);r=f(i+1,j)
            else:
                x=B[j][1]*sum(x[1] for x in A[:i]);r=f(i,j+1)
            q.append((x+r[0],x+r[1]))
        return min(a for a,b in q),max(b for a,b in q)
    return f(0,0)

def merges(A,B,i=0,j=0):
    if i==len(A) and j==len(B):
        yield ()
    for v in choices(A,B,i,j):
        for w in merges(A,B,i+(v==0),j+(v==1)):yield (v,*w)

def loose(A,B):
    v=h=0
    for ta,a in A:
        for tb,b in B:
            if ta==tb:h+=1
            else:v+=a*b*(1 if ta<tb else -1)
    return v-h,v+h
def sign(a,b):return 1 if a>0 else -1 if b<0 else 0
S=Counter()
patterns=list(combinations_with_replacement(range(3),3))
signs=list(product((-1,1),repeat=3))
for a,b,x,y in product(patterns,patterns,signs,signs):
    A=tuple(zip(a,x));B=tuple(zip(b,y))
    W=list(merges(A,B));s=[pathscore(A,B,w) for w in W]
    u,v=exact(A,B)
    assert (u,v)==(min(s),max(s)) and exact(B,A)==(-v,-u)
    j,k=loose(A,B);assert j<=u<=v<=k
    s0=sign(j,k);s1=sign(u,v);assert s0==0 or s0==s1
    # Merge enumeration always picks A first on a timestamp tie as its first choice.
    S["cases"]+=1;S["admissible_merges"]+=len(W)
    S["exact_certified"]+=bool(s1);S["pairwise_certified"]+=bool(s0)
    S["strictly_tighter"]+=(j,k)!=(u,v)
    S["arbitrary_tiebreak_overstates"]+=bool(s[0]) and not s1
    S["both_signs_possible"]+=u<0<v
    if len(W)>1:
        # Model a verified sub-order by refining the timestamps within each case
        watermark={};i=j=0
        for rank,vv in enumerate(W[0]):
            if vv==0:watermark[0,i]=3*len(W[0])*A[i][0]+rank;i+=1
            else:watermark[1,j]=3*len(W[0])*B[j][0]+rank;j+=1
        A1=[(watermark[0,i],v) for i,(_,v) in enumerate(A)]
        B1=[(watermark[1,i],v) for i,(_,v) in enumerate(B)]
        assert exact(A1,B1)==(s[0],s[0]) and u<=s[0]<=v
        S["refinements_checked"]+=1
print(json.dumps(dict(S),indent=2))
