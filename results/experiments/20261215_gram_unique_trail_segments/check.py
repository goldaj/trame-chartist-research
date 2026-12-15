from itertools import product
from collections import Counter,defaultdict
from functools import lru_cache
import json
A=(0,1,2)
CAP=6
def key(w):
    count=[0]*9
    for a,b in zip(w,w[1:]):
        count[3*a+b]+=1
    return (w[0],w[-1],*count)
D=defaultdict(list)
for n in range(1,CAP+1):
    for w in product(A,repeat=n):
        D[key(w)].append(w)
@lru_cache(None)
def walk(u,last,counts):
    if not any(counts):return ((u,),) if u==last else ()
    acc=[]
    for v in A:
        k=u*3+v
        if not counts[k]:continue
        c=list(counts)
        c[k]-=1
        acc.extend((u,)+tail for tail in walk(v,last,tuple(c)))
    return tuple(acc)
for g,V in D.items():
    u,v,*c=g
    assert tuple(V)==walk(u,v,tuple(c))
def branched(k):
    m=k[2:]
    return any(sum(n>0 for n in m[j:j+3])>1 for j in (0,3,6))
assert branched(key((0,1,0,2))) and len(D[key((0,1,0,2))])==1
assert len(D[key((0,1,0,2,0))])==2
def encode(w,mode,eos=False):
    buf=();out=[]
    def emit(b,t,reason):
        k=key(b)
        candidates=D[k]
        if mode!='fixed':
            assert len(candidates)<= (2 if mode=='one_bit' else 1)
        rank=(candidates.index(b) if mode=='one_bit' and len(candidates)>1 else None)
        out.append((t,reason,k,rank,len(b)))
    for i,x in enumerate(w,1):
        cand=buf+(x,)
        cut=False
        if mode=='branch':
            cut=branched(key(cand))
        elif mode in ('unique','one_bit'):
            cut=len(D[key(cand)])>(2 if mode=='one_bit' else 1)
        if cut:
            assert buf
            emit(buf,i,'next_symbol')
            buf=(x,)
        elif len(cand)==CAP:
            emit(cand,i,'cap')
            buf=()
        else:buf=cand
    if eos and buf:
        emit(buf,len(w),'eos')
    return out
out={}
for mode in ('fixed','branch','unique','one_bit'):
    C=Counter();hist=Counter()
    for w in product(A,repeat=8):
        normal=encode(w,mode,False)
        full=encode(w,mode,True)
        for t in range(1,len(w)):
            assert [v for v in normal if v[0]<=t]==encode(w[:t],mode,False)
        d=()
        for _,reason,k,r,n in full:
            V=D[k]; assert len(V[0])==n
            d+=V[r or 0]
            C['tokens']+=1
            C['one_read_latency']+=reason=='next_symbol'
            C['ambiguity_slots']+=len(V)>1
            C['rank_bits']+=r is not None
            hist[n]+=1
        C['words']+=1
        C['exact_decode']+=d==w
    out[mode]=dict(C,mean_length=8*C['words']/C['tokens'],length_freq=dict(sorted(hist.items())))
print(json.dumps(out,indent=2))
