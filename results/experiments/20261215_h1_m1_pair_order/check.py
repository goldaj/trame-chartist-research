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
swap=np.ones(30);swap[np.random.default_rng(20261215).choice(30,15,replace=False)]=-1
def shape(R,ok,S):
    a,b=R.T; aggregate=a+b;sign=np.sign(aggregate)
    anti=(a>0)&(b<0)|(a<0)&(b>0)
    d=np.sign(b-a)*sign*S
    def avg(m):return float(d[m].mean()) if m.any() else 0
    return np.array([avg(ok),avg(ok&anti),avg(ok&(np.arange(30)>=22))])
def token(B):
    arr=np.array(B)
    close=np.log(np.r_[arr[0,0],arr[:,3]])
    r=np.diff(close).reshape(30,2);ok=arr[:,4].reshape(30,2).all(axis=1)
    if sum(ok)<10:return None
    a,b=r[ok].T
    return np.r_[close[-1]-close[0],ok.mean(),np.abs(a+b).mean(),(a*b<0).mean(),
                 shape(r,ok,np.ones(30)),shape(r,ok,swap)]
U=np.tile([[1.,-2.]],(30,1));Q=np.ones(30,dtype=bool)
assert np.all(shape(U,Q,np.ones(30))==-shape(U[:,::-1],Q,np.ones(30)))
np.testing.assert_equal(U.sum(1),U[:,::-1].sum(1))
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
o=t-H;ok=np.array([k in A for k in o]);X=np.array([A.get(k,np.zeros(10)) for k in o])
res={}
for yr in (2020,2021):
    lo,hi=[int(np.datetime64(str(v),'s').astype(int)) for v in (yr,yr+1)]
    tr=ok&(t<lo-24*H);m=(o>=lo)&(t<hi);ev=ok&m
    yy=y[m];B0=(q[m]>p[m])==yy
    _,g=np.unique(o[m]//604800,return_inverse=True)
    N=np.c_[np.bincount(g,weights=yy),np.bincount(g,weights=~yy)]
    J=np.random.default_rng(20261215).integers(len(N),size=(1200,len(N)));Q=N[J].sum(1)
    P={'CUT':q.copy()}
    for k,F in dict(common=X[:,:4],ordered=X[:,:7],swapped=np.c_[X[:,:4],X[:,7:]]).items():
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
