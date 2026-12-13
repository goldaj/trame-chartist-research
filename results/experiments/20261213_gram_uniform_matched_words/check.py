from collections import Counter,defaultdict
from functools import lru_cache
from itertools import permutations,product
from fractions import Fraction
import json
def key(w):
    x=[0]*9
    for a,b in zip(w,w[1:]):x[3*a+b]+=1
    return w[0],w[-1],tuple(x)
def family(start,end,R):
    def children(s,l):
        for v in range(3):
            i=3*s+v
            if l[i]:yield v,l[:i]+(l[i]-1,)+l[i+1:]
    @lru_cache(None)
    def C(s,l):
        if not any(l):return int(s==end)
        return sum(C(v,l2) for v,l2 in children(s,l))
    def unrank(j):
        assert 0<=j<C(start,R)
        l=R;s=start;w=[s]
        while any(l):
            for v,l2 in children(s,l):
                q=C(v,l2)
                if j>=q:j-=q
                else:
                    l=l2;s=v;w.append(s);break
            else:raise AssertionError
        assert j==0 and s==end
        return tuple(w)
    return C(start,R),unrank
def old(start,R):
    options=[sorted(set(permutations([v for v in range(3) for _ in range(R[3*u+v])]))) for u in range(3)]
    H=Counter()
    for x in product(*options):
        lists=[list(q) for q in x]
        out=[];stack=[start]
        while stack:
            u=stack[-1]
            if lists[u]:stack.append(lists[u].pop())
            else:out.append(stack.pop())
        H[tuple(out[::-1])]+=1
    return H
def main():
    A=defaultdict(list)
    for x in product(range(3),repeat=8):A[key(x)].append(x)
    non=0;bad=0;nonwords=0;tv=Fraction();maxTV=Fraction();ex=None
    for (s,t,R),U in A.items():
        n,get=family(s,t,R)
        assert sorted(get(j) for j in range(n))==U
        H=old(s,R)
        assert set(H)<=set(U)
        bad+=len(H)!=len(U)
        m=sum(H.values());V=sum(abs(Fraction(H[x],m)-Fraction(1,n)) for x in U)/2
        if V:
            non+=1;nonwords+=n
        tv+=V*n
        if V>maxTV:
            maxTV=V
            ex=dict(words=n,local_lists=m,min_chance=str(Fraction(min(H.get(x,0) for x in U),m)),max_chance=str(Fraction(max(H.values()),m)))
    print(json.dumps(dict(classes=len(A),words=3**8,bias_classes=non,bias_words=nonwords,missing_classes=bad,word_weighted_TV=float(tv/3**8),maxTV=float(maxTV),example=ex)))
if __name__=="__main__":main()
