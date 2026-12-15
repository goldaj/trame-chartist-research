import hashlib,json,sys
from pathlib import Path
import numpy as np
import pandas as pd
from research.token_grammar.triscope import fit
DATA,REF=map(Path,sys.argv[1:3])
source_pins={2019:"0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c",2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
ref_pin="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
assert hashlib.sha256(REF.read_bytes()).hexdigest()==ref_pin
r=np.load(REF)
t,y,p,q=[r[x] for x in ("t","y","prior","cut")]
H=3600;o=t-H;y=y.astype(bool);assert len(o)==43800 and t.max()<1640995200

def feature(A):
    op,hi,lo,cl=A.T
    z=np.log(cl/op)
    O=np.log([hi.max()/op[0],lo.min()/op[0],cl[-1]/op[0]])
    def split(z):
        return np.stack([np.maximum(z,0),np.maximum(-z,0)])
    def center(z):
        W=split(z);n=W.sum(1)
        return np.divide(W@np.linspace(0,1,12),n,out=np.full(2,.5),where=n>0)
    n=split(z).sum(1)
    return np.r_[O,n/n.sum() if n.sum() else [.5,.5],center(z),center(np.roll(z,3))]

def token(o,V):
    stamps=range(o-35*300,o+1,300)
    if not all(t in V for t in stamps):return None
    return np.array([feature(a) for a in np.asarray([V[t] for t in stamps]).reshape(3,12,4)]).ravel()
a=np.zeros((12,4))+100;a[1,3]=103;a[4,3]=97
np.testing.assert_equal(feature(a)[3:5],feature(a[::-1])[3:5])
assert np.any(feature(a)[5:7]!=feature(a[::-1])[5:7])
B={i*300:(100,102,98,101) for i in range(1,37)}
np.testing.assert_equal(token(10800,B),token(10800,{**B,11100:(90,92,88,91)}))
assert token(10800,{i:v for i,v in B.items() if i!=300}) is None
V={}
for yr,h in source_pins.items():
    f=DATA/f"BTCUSD_bitstamp_1min_{yr}.csv.gz"
    assert hashlib.sha256(f.read_bytes()).hexdigest()==h
    a=pd.read_csv(f,usecols=["datetime_utc","open","high","low","close"])
    ts=pd.to_datetime(a.datetime_utc,utc=True).to_numpy(dtype="datetime64[s]").astype("int64")
    assert ts.max()<1640995200 and np.all(ts%60==0) and np.all(np.diff(ts)>0)
    A=a[["open","high","low","close"]].to_numpy()
    step=np.r_[0,np.flatnonzero(np.diff(ts//300))+1,len(ts)]
    for i,j in zip(step[:-1],step[1:]):
        if j-i==5 and ts[i]%300==0 and ts[j-1]-ts[i]==240:
            V[int(ts[i]+300)]=(A[i,0],A[i:j,1].max(),A[i:j,2].min(),A[j-1,3])
year=o.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
F=[token(s,V) if j>=2019 else None for s,j in zip(o,year)]
ok=np.array([v is not None for v in F]);tr=ok&(year==2019)&(t<1577836800)
X=np.array([x if x is not None else np.zeros(27) for x in F]).reshape(-1,3,9)
P={"CUT":q}
for key,cols in {"ohlc":range(3),"totals":range(5),"centres":range(7),"rotated":[*range(5),7,8]}.items():
    s=q.copy();s[ok]=fit(X[:,:,cols].reshape(len(X),-1),q,y,tr,ok);P[key]=s
out={}
for yr in (2020,2021):
    m=year==yr;Y=y[m];p0=p[m];base=(q[m]>p0)==Y
    _,g=np.unique(o[m].astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    S={}
    for k,W in P.items():
        w=W[m];hit=(w>p0)==Y;d=hit.astype(int)-base.astype(int)
        num=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)
        S[k]=dict(ba=float((hit[Y].mean()+hit[~Y].mean())/2),brier=float(np.mean((w-Y)**2)),
                  fix=int(sum(d==1)),harm=int(sum(d==-1)),
                  pp95=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out[yr]=dict(n=int(m.sum()),qualified=int(sum(m&ok)),scores=S)
print(json.dumps(dict(n_train=int(tr.sum()),ref_sha=ref_pin,source_pins=source_pins,years=out),indent=2))
