from itertools import product
from collections import Counter
import json
def vocab(w,k):
    return {w[j:j+n] for n in range(1,k+1) for j in range(len(w)-n+1)}
def choose(w,D):
    return max([k for k in range(1,min(3,len(w))+1) if w[:k] in D],default=1)
def greedy(w,D):
    i=0;out=[]
    while i<len(w):
        j=i+choose(w[i:],D);out.append((i,j,w[i:j]));i=j
    return out
def online(w,D,ext):
    out=[];i=0
    for t in range(1,len(w)+1):
        while i<t:
            z=w[i:t]
            if z in ext:break
            j=i+choose(z,D);out.append(((i,j,w[i:j]),t,False));i=j
    for e in greedy(w[i:],D):
        a,b,v=e
        out.append(((a+i,b+i,v),len(w),True))
    return out
def main():
    T=Counter();L=Counter()
    for ref in product(range(3),repeat=5):
        D=vocab(ref,3);ext={z[:-1] for z in D if len(z)>1}
        for w in product(range(3),repeat=6):
            expected=greedy(w,D);det=online(w,D,ext)
            assert [v for v,_,_ in det]==expected
            oracle={z[1] for z in expected}
            all_wrong=set()
            for i in range(1,len(w)):
                early=[v for v,t,c in det if t<=i and not c]
                assert early==expected[:len(early)]
                assert early==[v for v,t,c in online(w[:i],D,ext) if not c]
                naive={z[1] for z in greedy(w[:i],D)}-oracle
                T["eager_false_by_prefix"]+=len(naive)
                T["prefixes"]+=1;all_wrong.update(naive)
            T["cases"]+=1
            T["affected_words"]+=bool(all_wrong);T["eager_distinct_false"]+=len(all_wrong)
            for v,t,c in det:
                assert t>=v[1]
                L[t-v[1]]+=1
                T["flush"]+=c
                T["tokens"]+=1
    print(json.dumps(dict(metrics=T,delay=L)))
if __name__=="__main__":main()
