"""Recover relationship words with weighted or ordered local blocks."""
from collections import Counter,defaultdict
from datetime import timedelta
from pathlib import Path
import json,sys
from research.trame_parallel.world_stable_share import read
from research.trame_parallel.world_stable_alias import lex

MODES=("local","weight","relative","combined")
def make(a,b):
    x,y=lex(a,b)
    weight=(a[0]>b[0])-(a[0]<b[0])
    rel=(a[1]*b[0]>b[1]*a[0])-(a[1]*b[0]<b[1]*a[0])
    return (x,x+(weight,),x+(rel,),x+(weight,rel)),y

def run(a,b,n):
    train={name:defaultdict(Counter) for name in MODES};tests=[];base=Counter()
    valid=a.keys()&b.keys()
    for t in sorted(valid):
        if not all(t-timedelta(days=i) in valid for i in range(n+1)):
            continue
        s=t-timedelta(days=n);x,y=make((a[s],a[t]),(b[s],b[t]))
        if t.year==2019:
            for k,v in zip(MODES,x):train[k][v][y]+=1
            base[y]+=1
        else:tests.append((x,y))
    def mode(c):return min(c,key=lambda y:(-c[y],y))
    out={}
    for i,k in enumerate(MODES):
        score=Counter();c=defaultdict(Counter)
        look={x:mode(y) for x,y in train[k].items()}
        for xx,y in tests:
            x=xx[i];p=look.get(x,mode(base))
            c[x][y]+=1
            score["exact"]+=p==y
            score["fallback"]+=x not in look
            score["total"]+=p[0]==y[0]
            score["share"]+=p[1]==y[1]
        out[k]=dict(score=score,oracle=sum(max(v.values()) for v in c.values()))
    return dict(train=base.total(),evaluation=len(tests),arms=out)

if __name__=="__main__":
    a,b=make((900,1000),(1000,1010))
    c,d=make((900,910),(1000,1100))
    assert a[0]==c[0] and a[1]==c[1] and a[2]!=c[2] and b[1]!=d[1]
    z=read(Path(sys.argv[1]),"SplyCur")
    print(json.dumps({n:run(z["usdc"],z["usdt_eth"],n) for n in (1,7)},sort_keys=True,indent=2))
