from datetime import datetime
from pathlib import Path
import csv,gzip,hashlib,json
import numpy as np
from research.token_grammar.triscope import fit
H=3600;end=1640995200
PINS={2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
REF="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
def scale(x):
    a,d,b=x.partition(".")
    assert len(b.rstrip("0"))<=8
    return int(a)*10**8+int((b+"00000000")[:8])
def token(B):
    anchor=B[0][0];active=[r for r in B if r[4]]
    if not active:return None
    lo=anchor*999;hi=anchor*1001
    small=min(x[2] for x in active);large=max(x[1] for x in active)
    hits=[(i,u[0],u[1]*1000>=hi,u[2]*1000<=lo) for i,u in enumerate(active) if u[1]*1000>=hi or u[2]*1000<=lo]
    s=ext=0;one=False
    if hits:
        i,o,H,L=hits[0]
        if H and L:s=1 if o*1000>=hi else -1 if o*1000<=lo else 0
        else:s=1 if H else -1
    H=large*1000>=hi;L=small*1000<=lo
    if H and L:
        a=next(j for j,r in enumerate(active) if r[1]==large)
        b=next(j for j,r in enumerate(active) if r[2]==small)
        ext=(a<b)-(a>b)
    elif H or L:
        ext=1 if H else -1
        assert s==ext
    return np.array([np.log(B[-1][3]/anchor),np.log(large/small),int(H and L),len(active)/60,s,int(bool(s)),ext,int(bool(ext))])
assert token([(100000,100200,99800,100001,True)])[4]==0
assert token([(100000,100000,99890,99945,True),(99945,100500,99900,100100,True),(100100,100200,99600,99900,True)])[4]==-1
assert token([(100000,100000,99890,99945,True),(99945,100500,99900,100100,True),(100100,100200,99600,99900,True)])[6]==1
A={}
for year,hs in PINS.items():
    f=Path(f"input/BTCUSD_bitstamp_1min_{year}.csv.gz")
    with f.open("rb") as h:assert hashlib.file_digest(h,"sha256").hexdigest()==hs
    with gzip.open(f,"rt") as h:
        c=csv.reader(h);hdr=next(c);assert hdr[:6]==["datetime_utc","open","high","low","close","volume"]
        H0=-1;T=[];B=[];last=-1
        def flush():
            if len(T)==60 and T==list(range(H0,H0+H,60)) and H0+H<end:
                F=token(B)
                if F is not None:A[H0+H]=F
        for line in c:
            t=int(datetime.fromisoformat(line[0]).timestamp());assert t>last and t%60==0;last=t
            h=t//H*H
            if H0!=h:
                flush();H0=h;T=[];B=[]
            T.append(t)
            q=[scale(x) for x in line[1:5]]
            assert 0<q[2]<=min(q[0],q[3])<=max(q[0],q[3])<=q[1]
            B.append((*q,float(line[5])>0))
        flush()
f=Path("exotic54/private_predictions.npz");assert hashlib.sha256(f.read_bytes()).hexdigest()==REF
t,y,p,q=[np.load(f)[k] for k in ("t","y","prior","cut")]
assert max(t)<end and len(t)==43800
o=t-H;ok=np.array([k in A for k in o]);X=np.array([A.get(k,np.zeros(8)) for k in o])
cut=int(np.datetime64("2021","s").astype(int));tr=ok&(t<cut-24*H);ev=ok&(o>=cut)
P={"CUT":q};masks={"common":X[:,:4],"first":X[:,:6],"extrema":np.c_[X[:,:4],X[:,6:]]}
for k,x in masks.items():
    v=q.copy();v[ev]=fit(x,q,y,tr,ev);P[k]=v
res={}
for k,lo,hi in [("S1","2021","2021-07-01"),("S2","2021-07-01","2022"),("full","2021","2022")]:
    m=(o>=int(np.datetime64(lo,"s").astype(int)))&(o<int(np.datetime64(hi,"s").astype(int)))
    yy=y[m];B=(q[m]>p[m])==yy
    _,g=np.unique(o[m]//604800,return_inverse=True)
    N=np.c_[np.bincount(g,weights=yy),np.bincount(g,weights=~yy)]
    rg=np.random.default_rng(20261215);J=rg.integers(len(N),size=(1200,len(N)));Q=N[J].sum(1)
    D={}
    for l,P0 in P.items():
        w=P0[m];h=(w>p[m])==yy;v=h.astype(int)-B.astype(int)
        R=np.c_[np.bincount(g,weights=v*yy),np.bincount(g,weights=v*~yy)]
        delta=100*(R[J].sum(1)/Q).mean(1)
        D[l]=dict(ba=float((h[yy].mean()+h[~yy].mean())/2),brier=float(np.square(w-yy).mean()),
                  repair=int(sum(h&~B)),harm=int(sum(~h&B)),ci_pp=np.quantile(delta,[.025,.975]).tolist())
    dual=m&ok&(X[:,2]==1);both=dual&(X[:,5]==1)&(X[:,7]==1)
    res[k]=dict(n=int(sum(m)),eligible=int(sum(m&ok)),dual=int(dual.sum()),two_sides_certified=int(both.sum()),
      opposite=int(sum(both&(X[:,4]!=X[:,6]))),unknown_first=int(sum(dual&(X[:,5]==0))),scores=D)
print(json.dumps(dict(train=int(sum(tr)),results=res),indent=2))
