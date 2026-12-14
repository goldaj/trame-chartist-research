from itertools import product
from collections import Counter
import json

def move(x,a,i):
    if a==0:return x if i==1 else x+(x<2)-(x>2)
    return x if i==2 else max(0,min(4,x+a))

def run(w):
    edge=[(0,4)]*3;pot=[set(range(5)) for _ in range(3)]
    tails=[(0,-1)]*3
    for k,a in enumerate(w,1):
        for i in range(3):
            u,v=edge[i];edge[i]=move(u,a,i),move(v,a,i)
            assert all(move(x,a,i)<=move(x+1,a,i) for x in range(4))
            pot[i]={move(x,a,i) for x in pot[i]}
            assert edge[i]==(min(pot[i]),max(pot[i]))
            if len(pot[i])==1 and not tails[i][0]:tails[i]=k,edge[i][0]
    return tails

def main():
    n=Counter(); ex=None; by={} ; levels=Counter()
    for w in product((-1,0,1),repeat=10):
        a,b,c=run(w);k,z=a
        f=min([t[0] for t in (b,c) if t[0]] or [0])
        n["words"]+=1
        for key,zv in (("combined",a),("movement",b),("silence",c)):n[key+"_closed"]+=bool(zv[0])
        n["unique_vs_union"]+=bool(k and not f)
        n["union_only"]+=bool(f and not k)
        n["earlier_than_union"]+=bool(k and f and k<f)
        n["later_than_union"]+=bool(k and f and k>f)
        if k:levels[z]+=1
        key=(tuple(w.count(x) for x in (-1,0,1)),w[0],w[-1],sum(x!=y for x,y in zip(w,w[1:])),b,c)
        by.setdefault(key,{}).setdefault(a,w)
    for k,u in by.items():
        n["groups_different_tokens"]+=len(u)>1
        if any(c[0] for c in u) and any(not c[0] for c in u):
            n["groups_presence_diff"]+=1
            if ex is None:ex=[k,[(v,u[v]) for v in u][:4]]
    print(json.dumps(dict(metrics=n,levels=levels,collision=ex),indent=2))
if __name__=="__main__":main()
