from datetime import datetime
from pathlib import Path
import csv,gzip,hashlib,json
import numpy as np
from research.token_grammar.triscope import fit
H=3600;end=1640995200
PINS={2019:"0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c",2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
REF="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
def scale(x):
    a,d,b=x.partition(".")
    assert len(b.rstrip("0"))<=8
    return int(a)*10**8+int((b+"00000000")[:8])
from itertools import product,accumulate
from collections import Counter,defaultdict
def hit(w):return next((1 if q>=2 else -1 for q in accumulate(w) if abs(q)>=2),0)
def keys(w):
    rot=min(w[j:]+w[:j] for j in range(8))
    return rot,(rot,w[0],w[-1]),(w.count(-1),w.count(1),w[0],w[-1])
W={w:keys(w) for w in product((-1,0,1),repeat=8)}
C=[defaultdict(Counter) for _ in range(3)]
for w,k in W.items():
    for table,key in zip(C,k):table[key][hit(w)]+=1
def probs(c):
    n=sum(c.values());return [c[-1]/n,c[1]/n]
F={}
for w,k in W.items():
    a,b,c=[probs(U[j]) for U,j in zip(C,k)];h=hit(w)
    F[w]=np.r_[a,b,h==-1,h==1,c]
a=(1,1,-1,-1,0,0,0,0);b=a[2:]+a[:2]
np.testing.assert_equal(F[a][:2],F[b][:2]);assert hit(a)!=hit(b)
def token(B):
    if any(not any(v[4] for v in B[k:k+7]) for k in range(0,56,7)):return None
    marks=[B[0][0]]+[B[k][3] for k in range(6,56,7)]
    r=tuple(int(b*10000>=a*10001)-int(b*10000<=a*9999) for a,b in zip(marks,marks[1:]))
    if len(r)!=8:raise ValueError(r)
    return np.r_[np.log(B[-1][3]/B[0][0]),np.log(max(t[1] for t in B)/min(t[2] for t in B)),
                 r.count(-1)/8,r.count(1)/8,F[r]]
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
o=t-H;ok=np.array([k in A for k in o]);X=np.array([A.get(k,np.zeros(12)) for k in o])
res={}
for yr in (2020,2021):
    lo,hi=[int(np.datetime64(str(v),'s').astype(int)) for v in (yr,yr+1)]
    tr=ok&(t<lo-24*H);m=(o>=lo)&(t<hi);ev=ok&m
    yy=y[m];B0=(q[m]>p[m])==yy
    _,g=np.unique(o[m]//604800,return_inverse=True)
    N=np.c_[np.bincount(g,weights=yy),np.bincount(g,weights=~yy)]
    J=np.random.default_rng(20261215).integers(len(N),size=(1200,len(N)));Q=N[J].sum(1)
    P={'CUT':q.copy()}
    for k,F in dict(common=X[:,:4],cycle=X[:,:6],anchored=np.c_[X[:,:4],X[:,6:8]],exact=np.c_[X[:,:4],X[:,8:10]],swapped=np.c_[X[:,:4],X[:,10:12]]).items():
        v=q.copy();v[ev]=fit(F,q,y,tr,ev);P[k]=v
    W=(P['swapped'][m]>p[m])==yy
    def ci(a,b):
        d=a.astype(int)-b.astype(int)
        R=np.c_[np.bincount(g,weights=d*yy),np.bincount(g,weights=d*~yy)]
        return np.quantile(100*(R[J].sum(1)/Q).mean(1),[.025,.975]).tolist()
    scores={}
    for k,v in P.items():
        w=v[m];h=(w>p[m])==yy
        scores[k]=dict(ba=float((h[yy].mean()+h[~yy].mean())/2),brier=float(np.square(w-yy).mean()),
                       repair=int(sum(h&~B0)),harm=int(sum(~h&B0)),ci_cut=ci(h,B0),ci_swapped=ci(h,W))
    res[str(yr)]=dict(n=int(sum(m)),eligible=int(sum(ev)),train=int(sum(tr)),scores=scores)
print(json.dumps(dict(pins=PINS,reference=REF,results=res),indent=2))
