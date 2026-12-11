from itertools import product
from collections import Counter

def cut(w,all_scales=True):
    d=[]
    for i,x in enumerate(w[1:],1):
        a,b=w[i-1]//2,w[i-1]%2
        y=x//2
        d.append((a==y)-(b==y))
        if i<5:continue
        z=sum(d)
        ks=(2,3,4) if all_scales else (2,)
        if z and all(z*sum(d[-k:])<0 for k in ks):
            return i+1, 1 if z>0 else -1
    return 0,0

if __name__=="__main__":
    assert cut((1,2,0,0,1,0,0))==(7,-1)
    c=Counter();r=0
    for w in product(range(4),repeat=8):
        c[cut(w)[0]]+=1
        r+=cut(w,False)[0]>0
    assert c=={0:63472,7:768,8:1296}
    assert r==12072
    print(c,r)
