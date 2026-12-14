from collections import Counter, defaultdict
from itertools import product
import json

ALPHABET=range(3)
def stats(p):
    C=Counter(p)
    T=Counter(zip(p,p[1:]))
    prev=p[-1]
    ctx=sum(T[prev,k] for k in ALPHABET)
    return C,T,ctx

def fire(p,a):
    if not p:return False
    C,T,ctx=stats(p)
    return ctx>=3 and 2*(T[p[-1],a]+1)*(len(p)+3)<=(C[a]+1)*(ctx+3)

def emit(word):
    for i,a in enumerate(word):
        if fire(word[:i],a):return i+1
    return None

def run():
    overall=Counter()
    for w in product(ALPHABET,repeat=9):
        j=emit(w)
        swapped=tuple((a+1)%3 for a in w)
        assert j==emit(swapped)
        if j:assert j==emit(w[:j]+(0,1,2))
        overall[j or 0]+=1
    res={}
    example=None
    for n in range(1,9):
        groups=defaultdict(Counter)
        first={}
        count=Counter()
        for p in product(ALPHABET,repeat=n):
            if emit(p):continue
            pp=p[:1]+p[1:-1][::-1]+p[-1:] if n>=2 else p
            assert pp[0]==p[0] and pp[-1]==p[-1] and Counter(pp)==Counter(p)
            free=emit(pp) is None
            C,T,c=stats(p)
            key=(*[C[i] for i in ALPHABET],p[0],p[-1],c)
            for a in ALPHABET:
                now=int(fire(p,a))
                k=(*key,a)
                count["branches"]+=1
                count["boundaries"]+=now
                if k not in first:first[k]=(p,now)
                if (example is None) and first[k][1]!=now:
                    example=dict(prefix1=first[k][0],prefix2=p,next_symbol=a,status=[first[k][1],now],key=k)
                groups[k][now]+=1
                if free:
                    count["reversal_matched"]+=1
                    count["reversal_different"]+=int(now!=fire(pp,a))
        count["cells"]=len(groups)
        count["mixed_cells"]=sum(len(g)>1 for g in groups.values())
        count["minimum_errors_order_blind"]=sum(min(g[0],g[1]) for g in groups.values())
        res[n]=dict(count)
    assert sum(overall.values())==3**9
    return dict(first_hits=dict(sorted(overall.items())),prefix_layers=res,minimal_example=example)

if __name__=="__main__":
    print(json.dumps(run(),indent=2))
