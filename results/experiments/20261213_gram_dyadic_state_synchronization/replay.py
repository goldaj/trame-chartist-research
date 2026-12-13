from itertools import product
from collections import Counter
import hashlib,json,sys
from pathlib import Path
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=="b3c279d359a1fd94c5488aa9b9ebfa55e7e5ae9d7034a341ef51e81a5a67eed0"
tab={(k,d,x):(o,j) for k,d,x,o,j in json.loads(src)["tab"]}
symbols=list(product((1,2),(-2,-1,1,2)))
A=M=127
images={(m,z):sum(1<<j for j in {tab[k,*z][1] for k in range(7) if m&(1<<k)}) for m in range(1,128) for z in symbols}
def single(m):return m.bit_count()==1
def step(m,prev,h,z):
    d,x=z;n=images[m,z]
    return n,x,(h or (1 if single(n) else 2)) if prev==x and d==1 else h
dp=Counter({(M,0,0):1})
out={}
for n in range(1,9):
    nxt=Counter()
    for (m,prev,h),num in dp.items():
        for z in symbols:nxt[step(m,prev,h,z)]+=num
    assert sum(nxt.values())==8**n
    syn=sum(num for (m,_,_),num in nxt.items() if single(m))
    triggered=sum(num for (_,_,h),num in nxt.items() if h)
    false=sum(num for (_,_,h),num in nxt.items() if h==2)
    if n<=4:
        b=Counter()
        for w in product(symbols,repeat=n):
            poss=set(range(7));p=h=0
            for z in w:
                poss={tab[k,*z][1] for k in poss}
                d,x=z
                if not h and p==x and d==1:h=1 if len(poss)==1 else 2
                p=x
            b[sum(1<<k for k in poss),p,h]+=1
        assert b==nxt
    out[n]={"all":8**n,"synchronized":syn,"mask_types":len({m for m,_,_ in nxt}),"twin_triggered":triggered,"twin_false_at_trigger":false}
    dp=nxt
# The two rational states 2 and 0 occupy classes 5 and 3.
p,q=5,3
for _ in range(1000):
    op,p=tab[p,1,1];oq,q=tab[q,1,1]
    assert op==oq==0 and p!=q
    assert tab[p,1,2][0]==1 and tab[q,1,2][0]==0
print(json.dumps(out,indent=2))
