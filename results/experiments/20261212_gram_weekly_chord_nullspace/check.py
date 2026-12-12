from itertools import product
from collections import defaultdict

def encode(w):
    a,b=w[0]+w[1],w[2]+w[3]
    return a+b,a-b

def alt(w):
    return all(a*b==-1 for a,b in zip(w,w[1:]))

def main():
    words=list(product((-1,0,1),repeat=4))
    collided_observed=[]
    for name,key in [('pair sums',encode),('plus latest',lambda w:encode(w)+(w[0],)),('raw',lambda w:w)]:
        d=defaultdict(list)
        for w in words:d[key(w)].append(w)
        print(name,len(d),'words in non-injective fibers',sum(len(v) for v in d.values() if len(v)>1),'max_n',max(map(len,d.values())))
        for lab,func in [('latest sign',lambda w:w[0]),('latest pair order',lambda w:(w[0]>w[1])-(w[0]<w[1])),('strict alternation',alt)]:
            k=[v for v in d.values() if len(set(map(func,v)))>1]
            print(lab,len(k),sum(map(len,k)),k[0][:5] if k else [])
    for a,b,c,d in words:
        t=encode((a,b,c,d))
        assert t==encode((b,a,c,d))==encode((a,b,d,c))==encode((b,a,d,c))
        assert ((t[0]+t[1])//2,(t[0]-t[1])//2)==(a+b,c+d)
if __name__=='__main__':main()
