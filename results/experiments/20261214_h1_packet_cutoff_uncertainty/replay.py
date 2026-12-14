import csv,gzip,hashlib,json,sys
from pathlib import Path
from datetime import datetime,timezone
from decimal import Decimal
import numpy as np
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
PIN={2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
def check(p,h):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h

from collections import Counter

def scan(w):
    S={((),0)}; clocks=[0,0,0];K=Counter()
    for i,x in enumerate(w,1):
        if x==0:continue
        U=set()
        for a,b in S:
            U.add((a+(x,),b))
            if a and a[-1]==-x: U.add((a[:-1],b))
            if b==0 and len(a)>=2 and a[-2]==-x:U.add((a[:-2]+a[-1:],1))
        S=U;K[x]+=1
        for j in (0,1):
            if not clocks[j] and any(not a and b<=j for a,b in S):clocks[j]=i
        if not clocks[2] and all(K[z]==K[-z] for z in (1,2)):clocks[2]=i
        assert ((),0) not in S or (K[1]==K[-1] and K[2]==K[-2])
        assert ((),1) not in S or (K[1]==K[-1] and K[2]==K[-2])
    return clocks



def feat(a):
    if len(a)!=9 or any(col[0]!=a[0][0]+60*i for i,col in enumerate(a)):return None
    p=[col[1] for col in a]
    R=tuple(float(10000*(x-q)/q) for x,q in zip(p[1:],p))
    sign=int(p[-1]>p[0])-int(p[-1]<p[0])
    return R,sign

def series(path,y):
    check(path,PIN[y]); prev=B(y)-60; day=[]; M={}
    with gzip.open(path,"rt") as f:
        for r in csv.DictReader(f):
            t=int(datetime.fromisoformat(r["datetime_utc"]).timestamp())
            assert B(y)<=t<B(y+1) and t%60==0 and t>prev;prev=t
            if t%3600==3060:day=[]
            if t%3600<3060:continue
            day.append((t,Decimal(r["close"])))
            if t%3600==3540:
                x=feat(day)
                if x is not None:M[t+60]=x
    return M

def types(r,cut):return tuple(int(np.sign(x))*(1+int(abs(x)>cut)) for x in r)
def dec(r,m):
    lo,hi=max(0.,m-1),m+1
    cuts=sorted({lo,hi}|{abs(x) for x in r if lo<=abs(x)<=hi})
    C=[scan(types(r,k)) for k in cuts]
    vals=list(map(set,zip(*C)))
    nominal=scan(types(r,m))
    assert all(n in S for n,S in zip(nominal,vals))
    return C[0],C[-1],vals,nominal

def main(y20,y21,ref):
    assert scan((1,2,-1,-2))==[0,4,4] and scan((0,1,-1,0))==[3,3,3]
    assert types((1,-1,0,2),1)==(1,-1,0,2)
    check(ref,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
    X=series(y20,2020)|series(y21,2021)
    with np.load(ref,allow_pickle=False) as g:
        use=(g["t"]>=B(2020))&(g["t"]<B(2022))
        t,y,prior,p=(g[k][use] for k in ("t","y","prior","cut"))
    R=[X.get(int(o),(None,0))[0] for o in t-3600]
    z=np.array([v for i,r in enumerate(R) if t[i]<B(2021) and r is not None for v in r if v!=0])
    md=float(np.median(np.abs(z)))
    y=y.astype(bool);pred=p>prior;err=pred!=y;test=(t>=B(2021));den=[int(np.sum((y==k)&test)) for k in (0,1)]
    base=float(((pred[y&test]).mean()+(~pred[(~y)&test]).mean())/2)
    n=Counter(); arms=[Counter() for _ in range(3)]; e=[0,0]
    for j in np.flatnonzero(test):
        if R[j] is None:continue
        L,H,S,N=dec(R[j],md)
        for k in range(3):
            c=arms[k]; c["nominal_close"]+=N[k]>0
            c["certified_close"]+=len(S[k])==1 and 0 not in S[k]
            c["certified_open"]+=S[k]=={0}
            c["ambiguous"]+=len(S[k])>1
            c["missed_by_endpoint_check"]+=len(S[k])>1 and L[k]==H[k]
        n["eligible"]+=1
        n["nominal_gap"]+=N[0]!=N[1]
        if len(S[0])==len(S[1])==1 and S[0]!=S[1]:
            n["certified_gap"]+=1
            if err[j]:e[int(y[j])]+=1
    assert n["eligible"]==8760 and n["nominal_gap"]==457
    print(json.dumps(dict(metrics=n,arms=arms,errors=e,CUT=base,ceiling=base+sum(e[k]/(2*den[k]) for k in (0,1))),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
