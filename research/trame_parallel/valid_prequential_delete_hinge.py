from itertools import product
from collections import Counter

def cut(w):
    for n in range(5,9):
        m=n-1;s,t=w[n-2:n]
        b=sum(x==s for x in w[:n-2]);c=sum(x==t for x in w[:m])
        a=sum(w[i]==s and w[i+1]==t for i in range(m-1))
        if (2*a+1)*(2*m+4)<=(2*c+1)*(2*b+4):continue
        hits=0
        for i in range(1,m-1):
            l,x,r=w[i-1:i+2]
            k=a+(l==s and r==t)-(l==s and x==t)-(x==s and r==t)
            u=b-(x==s);q=c-(x==t)
            hits+=(2*k+1)*(2*(m-1)+4)<(2*q+1)*(2*u+4)
        if hits==1:return n
    return 0

if __name__=="__main__":
    c=Counter(cut(w) for w in product(range(4),repeat=8))
    assert c=={0:53272,5:3840,6:1728,7:2976,8:3720}
    print(c)
