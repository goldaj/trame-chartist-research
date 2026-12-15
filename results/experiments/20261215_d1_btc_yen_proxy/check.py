from pathlib import Path
import hashlib,json,sys
import numpy as np
from research.token_grammar.wickchoir import read,bars
from research.token_grammar.triscope import fit
src=Path(sys.argv[1]);raw=src.read_bytes()
pin="2a1cd3bb7b3d82191b4a54a52354a9e8a53e8f3344adbcd03fd48532e0b9562b"
assert hashlib.sha256(raw).hexdigest()==pin
import csv
DAY=86400;H=3600;end=1640995200
D={}
s=raw.decode();i=s.index("SERIES_CODE,")
for x in csv.DictReader(s[i:].splitlines()):
    d=x["SURVEY_DATES"];assert len(d)==8 and d<"20220101"
    if x["SERIES_CODE"]!="FXERD04" or x["VALUES"]=="null":continue
    k=int(np.datetime64(d[:4]+"-"+d[4:6]+"-"+d[6:],"s").astype(int));v=float(x["VALUES"])
    assert k not in D and v>0 and np.isfinite(v)
    D[k]=v
G=np.array(sorted(D));assert len(G)==2937
f=Path("daily39/private_predictions.npz")
rf="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
assert hashlib.sha256(f.read_bytes()).hexdigest()==rf
t,y,p,q=[np.load(f)[k] for k in ("t","y","prior","additive")];o=t-DAY
assert len(t)==1826 and max(t)<end
z,X=read("H1",Path("input"),H);k=z<end;z,X=z[k],X[k]
s0="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
assert hashlib.sha256(z.astype("<i8").tobytes()+X.astype("<f8").tobytes()).hexdigest()==s0
k,y0=bars(z,X,DAY,H);B0=dict(zip(k,y0[:,3]))
np.testing.assert_equal(np.array([B0[k]>B0[j] for j,k in zip(o,t)]),y)
def token(origin,D):
    xs=origin-DAY*np.array([0,1,5]);j=np.searchsorted(G,xs-2*DAY,side="right")-1
    if np.min(j)<1 or any(k not in B0 for k in xs) or np.any(xs-G[j-1]>7*DAY):return None
    assert np.all(G[j]+2*DAY<=xs)
    b,f,g=[np.log(v) for v in ([B0[k] for k in xs],[D[k] for k in G[j]],[D[k] for k in G[j-1]])]
    v=b[0]-b[1:];u=f[0]-f[1:];w=g[0]-g[1:]
    return np.r_[(xs-G[j])[0]/DAY,int(j[0]==j[1]),v,u,w,v+u]
R=[token(k,D) for k in o];ok=np.array([v is not None for v in R])
A=np.array([v if v is not None else np.zeros(10) for v in R])
i=np.flatnonzero(ok)[0]
D1={k:(v if k+2*DAY<=o[i] else 5*v) for k,v in D.items()};np.testing.assert_equal(token(o[i],D1),A[i])
def dt(z):return int(np.datetime64(str(z),"s").astype(int))
cut=dt(2019);tr=ok&(t<cut-20*DAY);ev=ok&(o>=cut)
P={"TWIN":q}
for k,x in dict(usd=A[:,:4],jpy_proxy=np.c_[A[:,:2],A[:,8:10]],both=A[:,:6],lagged=np.c_[A[:,:4],A[:,6:8]]).items():
    w=q.copy();w[ev]=fit(x/np.maximum(np.std(x[tr],axis=0),1e-8),q,y,tr,ev);P[k]=w
res={}
for k,lo,hi in [("2019",2019,2020),("2020",2020,2021),("2021",2021,2022),("full",2019,2022)]:
    m=(o>=dt(lo))&(t<dt(hi));y1=y[m];B=(q[m]>p[m])==y1
    _,g=np.unique(o[m].astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)
    N=np.c_[np.bincount(g,weights=y1),np.bincount(g,weights=~y1)]
    rg=np.random.default_rng(20261215);J=rg.integers(len(N),size=(1200,len(N)));Q=N[J].sum(1)
    D0={}
    for l,P0 in P.items():
        w=P0[m];h=(w>p[m])==y1;v=h.astype(int)-B.astype(int)
        R=np.c_[np.bincount(g,weights=v*y1),np.bincount(g,weights=v*~y1)]
        delta=100*(R[J].sum(1)/Q).mean(1)
        D0[l]=dict(ba=float((h[y1].mean()+h[~y1].mean())/2),brier=float(np.square(w-y1).mean()),
                  repair=int(sum(h&~B)),harm=int(sum(~h&B)),ci_pp=np.quantile(delta,[.025,.975]).tolist())
    matched=m&ok
    res[k]=dict(n=int(sum(m)),eligible=int(sum(matched)),fx_carried=int(sum(matched&(A[:,1]==1))),
     changed_sign_1=int(sum(matched&(np.sign(A[:,2])!=np.sign(A[:,8])))),
     changed_sign_5=int(sum(matched&(np.sign(A[:,3])!=np.sign(A[:,9])))),scores=D0)
print(json.dumps(dict(source=pin,reference=rf,source_btc=s0,train=int(sum(tr)),results=res),indent=2))
