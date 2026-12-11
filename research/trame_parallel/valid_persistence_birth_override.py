from itertools import product
from collections import Counter

def pairs(w):
    a=[]; i=0
    while i<len(w):
        j=i+1
        while j<len(w) and w[j]==w[i]:j+=1
        if (i==0 or w[i]>w[i-1]) and (j==len(w) or w[i]>w[j]):a.append(i)
        i=j
    out=[]
    for i in a:
        better=[j for j in a if (w[j],-j)>(w[i],-i)]
        if not better:continue
        bridge=max(min(w[min(i,j):max(i,j)+1]) for j in better)
        if w[i]>bridge:out.append((w[i],w[i]-bridge))
    return out

def cut(w):
    for n in range(5,9):
        x=pairs(w[:n])
        if len(x)<2:continue
        m=max(d for b,d in x)
        y=[b for b,d in x if d==m]
        if len(y)==1 and y[0]<max(b for b,d in x):return n
    return 0

def check():
    c=Counter();rev=0
    for w in product(range(4),repeat=8):
        x=cut(w);c[x]+=1
        rev+=x!=cut(w[::-1])
    assert c=={0:64179,5:128,6:304,7:436,8:489}
    assert rev==1288
    print(dict(c),rev)
if __name__=="__main__":
    check()
