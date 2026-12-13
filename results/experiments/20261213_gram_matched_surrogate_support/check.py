from collections import defaultdict,Counter
from itertools import product
import json
def full(w):
    stk=[];closed=removed=area=0
    run=0;p=None;par=mode=0;events=[]
    for i,k in enumerate(w):
        run=run+1 if k==p else 1
        par ^= k==1
        if k==p==mode:
            events.append((i,mode));mode,par=par,0
        if k!=p:
            if k not in stk:stk.append(k)
            else:
                e=stk.index(k)+1
                A=stk[e:];del stk[e:]
                closed+=1;removed+=len(A);area+=sum(v-k for v in A)
        p=k
    return (closed,removed,len(stk),area),run,tuple(events)
def gram(w,k):
    return tuple(sorted(Counter(w[j:j+k] for j in range(len(w)-k+1)).items()))
def main():
    D=[defaultdict(list) for _ in range(3)]
    for w in product(range(3),repeat=8):
        v=full(w)
        for i in range(9):assert full(w[:i])[2]==tuple(e for e in v[2] if e[0]<i)
        k=(w[0],w[-1])
        for i,d in enumerate(D,1):
            k+=gram(w,i),
            d[k].append(v)
    R=[]
    for d in D:
        n=sum(map(len,d.values()))
        R.append(dict(words=n,classes=len(d),single=sum(len(v)==1 for v in d.values()),
                      mean_size=sum(len(v)**2 for v in d.values())/n,
                      able=[sum(len(v) for v in d.values() if len(set(q[i] for q in v))>1) for i in range(3)]))
    assert all(r["words"]==3**8 for r in R)
    for a,b in zip(D,D[1:]):
        z=Counter()
        for k,v in b.items():z[k[:-1]]+=len(v)
        assert dict(z)=={k:len(v) for k,v in a.items()}
    for a,b in zip(R,R[1:]):
        assert a["single"]<=b["single"] and all(x>=y for x,y in zip(a["able"],b["able"]))
    print(json.dumps(R))
if __name__=="__main__":main()
