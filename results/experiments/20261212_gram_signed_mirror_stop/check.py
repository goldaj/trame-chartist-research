from itertools import product
from collections import Counter,defaultdict
def parse(x,mode=0):
    start=0;e=[]
    for end in range(4,len(x)+1):
        if end-start<4:continue
        a,b,c,d=x[end-4:end]
        yes=(bool(a) and d==-a and c==-b if mode==0 else
             bool(a and d) and a+b+c+d==0 if mode==1 else True)
        if yes:
            e.append(end);start=end
    return tuple(e),tuple(x[start:])
def main():
    assert parse((1,-1,-1,1))[0]==() and parse((1,-1,1,-1))[0]==(4,)
    assert parse((1,-1,-1,1),1)[0]==parse((1,-1,1,-1),1)[0]==(4,)
    stat=Counter(); g=defaultdict(set);n=Counter()
    for x in product((-1,0,1),repeat=8):
        out=[parse(x,m) for m in range(3)]
        for m,(e,t) in enumerate(out):
            assert e==parse(tuple(-k for k in x),m)[0]
            assert t==x[e[-1]:] if e else t==x
            for cut in range(9):assert parse(x[:cut],m)[0]==tuple(i for i in e if i<=cut)
            stat[m,len(e)]+=1
        e=out[0][0]
        stat['same_return']+=e==out[1][0]
        stat['same_fixed']+=e==out[2][0]
        k=(x.count(-1),x.count(0),x.count(1))
        g[k].add(e);n[k]+=1
    print(dict(stat))
    print(len(g),sum(len(h)>1 for h in g.values()),sum(n[k] for k,h in g.items() if len(h)>1))
if __name__=='__main__':main()
