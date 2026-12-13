from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
import hashlib,json,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()==sys.argv[2]
tab={(k,d,x):(o,j) for k,d,x,o,j in json.loads(raw)["tab"]}
symbol=list(product((1,2,3),(-2,-1,1,2)))
reps=list(map(F,("-5/2","-2","-1","0","1","2","5/2")))
def state(a):
    assert -3<a<3
    return next(i for i,v in enumerate((a<-2,a==-2,-2<a<0,a==0,0<a<2,a==2,a>2)) if v)
def exact(w,a):
    t=n=0;last=None
    for d,x in w:
        t+=d;a=a/(2**d)+x
        if abs(a)>=3:
            n+=1;last=(t,1 if a>0 else -1);a=F(0)
    return state(a),n,last
@lru_cache(maxsize=40000)
def block(w):
    rows=[]
    for k in range(7):
        t=n=0;last=None
        for d,x in w:
            t+=d;o,k=tab[k,min(d,2),x]
            if o:
                n+=1;last=(t,o)
        rows.append((k,n,last))
    return sum(d for d,_ in w),tuple(rows)
def join(a,b):
    ta,ra=a;tb,rb=b
    rows=[]
    for k,n,l in ra:
        k1,n1,l1=rb[k]
        rows.append((k1,n+n1,(ta+l1[0],l1[1]) if l1 is not None else l))
    return ta+tb,tuple(rows)
def reset(a,b):
    ta,ra=a;_,rb=b
    k,n,l=ra[3];k1,n1,l1=rb[3]
    return k1,n+n1,(ta+l1[0],l1[1]) if l1 is not None else l
zero=block(())
count=dict(splits=0,split_states=0,associativity=0,wrong_count=0,wrong_latest=0,wrong_final=0,wrong_any=0)
first=None
for i,w in enumerate(product(symbol,repeat=4)):
    seq=tuple(exact(w,a) for a in reps)
    for j in (1,2,3):
        a,b=block(w[:j]),block(w[j:]);full=join(a,b)
        assert full[1]==seq
        assert join(full,zero)==join(zero,full)==full
        count["splits"]+=1;count["split_states"]+=7
        naive=reset(a,b)
        wrong=[x!=y for x,y in zip(naive,seq[3])]
        for key,bad in zip(("wrong_final","wrong_count","wrong_latest"),wrong):
            count[key]+=int(bad)
        count["wrong_any"]+=int(any(wrong))
        if wrong[1] and first is None:first=dict(word=w,cut=j,truth=seq[3],naive=naive)
    if i%13==0:
        for j,k in ((1,2),(1,3),(2,3)):
            a,b,c=block(w[:j]),block(w[j:k]),block(w[k:])
            assert join(join(a,b),c)==join(a,join(b,c))
            count["associativity"]+=1
print(json.dumps(dict(metrics=count,counterexample=first),indent=2))
