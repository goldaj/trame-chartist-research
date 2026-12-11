from itertools import product
from collections import Counter

def pairs(w):
    p=[-1]*len(w)
    out=[]
    def root(x):
        while p[x]!=x:x=p[x]
        return x
    def merge(a,b,level):
        a,b=root(a),root(b)
        if a==b:return
        if (w[a],-a)<(w[b],-b):a,b=b,a
        p[b]=a
        if w[b]>level:out.append((w[b],w[b]-level))
    for level in range(3,-1,-1):
        for i,k in enumerate(w):
            if k!=level:continue
            p[i]=i
            if i>0 and p[i-1]>=0:merge(i,i-1,level)
            if i+1<len(w) and p[i+1]>=0:merge(i,i+1,level)
    return out

def hit(w):
    a=pairs(w)
    if len(a)<2:return False
    m=max(d for b,d in a)
    winners=[b for b,d in a if d==m]
    return len(winners)==1 and winners[0]<max(b for b,d in a)

def run():
    assert sorted(pairs((3,2,3,0,2)))==[(2,2),(3,1)]
    c=Counter()
    for w in product(range(4),repeat=8):
        n=next((k for k in range(5,9) if hit(w[:k])),None)
        if n is not None:
            c[n]+=1
            assert hit(w[:n][::-1])
    assert dict(c)=={5:128,6:304,7:436,8:489}
    return c

if __name__=="__main__":
    print(run())
