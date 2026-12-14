import csv,gzip,hashlib,json,sys
from pathlib import Path
from datetime import datetime,timezone
from decimal import Decimal
import numpy as np
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
PIN={2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
def check(p,h):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h

def race(sign,v,budget):
    u=[0,0]
    for i,(z,x) in enumerate(zip(sign,v),1):
        if z:
            k=int(z>0);u[k]+=x
            if u[k]>=budget:return z*i
    return 0
def feat(a):
    if len(a)!=60 or any(col[0]!=a[0][0]+60*i for i,col in enumerate(a)):return None
    p=[col[1] for col in a];v=[col[2] for col in a]
    if not all(x.is_finite() and x>=0 for x in v):return None
    b=sum(v[:30])/2
    if b<=0:return None
    q=tuple(int(x>o)-int(x<o) for x,o in zip(p[30:],p[29:-1]));r=v[30:]
    C=(race(q,r,b),race(q,[1]*30,15),race(q,r[-11:]+r[:-11],b))
    return C,q,r,b

def series(path,y):
    check(path,PIN[y]); prev=B(y)-60; day=[]; M={}
    with gzip.open(path,"rt") as f:
        for r in csv.DictReader(f):
            t=int(datetime.fromisoformat(r["datetime_utc"]).timestamp())
            assert B(y)<=t<B(y+1) and t%60==0 and t>prev;prev=t
            if t%3600==0:day=[]
            day.append((t,Decimal(r["close"]),Decimal(r["volume"])))
            if t%3600==3540:
                x=feat(day)
                if x is not None:M[t+60]=x
    return M

from collections import Counter
def sig(x):return int(x>0)-int(x<0)
def token_set(q,r,l,u):
    seen={l,u};y=[0,0]
    for s,x in zip(q,r):
        if not s:continue
        k=int(s>0);y[k]+=x
        if l<=y[k]<=u:seen.add(y[k])
    return {race(q,r,b) for b in seen}
def main(y20,y21,ref):
    w=(-2,1,2,-2,-2);q=list(map(sig,w));r=list(map(abs,w));a,b=race(q,r,2),race(q,r,6)
    assert a<0 and b<0 and any(x>0 for x in token_set(q,r,2,6))
    check(ref,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
    M=series(y20,2020)|series(y21,2021)
    with np.load(ref,allow_pickle=False) as g:
        use=(g["t"]>=B(2021))&(g["t"]<B(2022))
        t,y,prior,p=(g[k][use] for k in ("t","y","prior","cut"))
    assert len(t)==8760
    d=p>prior;y=y.astype(bool);err=d!=y;den=[int(np.sum(y==k)) for k in (0,1)]
    ba=float((d[y].mean()+(~d[~y]).mean())/2);n=Counter();e=[0,0]
    for i,o in enumerate(t-3600):
        v=M.get(int(o))
        if v is None:continue
        (a,count,_),q,r,b=v
        l=b*Decimal("0.90");u=b*Decimal("1.10")
        s=token_set(q,r,l,u);sides=set(map(sig,s));lo,hi=race(q,r,l),race(q,r,u)
        assert a in s and lo in s and hi in s and (len(s)==1)==(lo==hi)
        n["eligible"]+=1
        n["certain_time_and_side"]+=len(s)==1 and 0 not in s
        n["certain_open"]+=s=={0}
        n["certain_side_only"]+=len(s)>1 and len(sides)==1
        n["endpoint_false_sign"]+=bool(lo and hi and sig(lo)==sig(hi) and len(sides)>1)
        n["nominal_opposition"]+=a*count<0
        if a*count<0 and len(sides)==1:
            n["certified_opposition"]+=1
            if err[i]:e[int(y[i])]+=1
    assert n["eligible"]==8759 and n["nominal_opposition"]==1473
    print(json.dumps(dict(metrics=n,errors=e,CUT=ba,ceiling=ba+sum(e[k]/(2*den[k]) for k in (0,1))),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
