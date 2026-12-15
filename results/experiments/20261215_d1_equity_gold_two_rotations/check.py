from pathlib import Path
import hashlib,json,sys
import numpy as np
from research.token_grammar.triscope import fit
src,gold=map(Path,sys.argv[1:3])
old="0efe2cb7f39cc3572b76c392ba3c3a21037b2498522180357cf3d3c702d1ec74"
gpin="54664782832f03ee3e2160f43a8b715742c8da73a7caed407bd4b9c714461d32"
assert hashlib.sha256(src.read_bytes()).hexdigest()==old and hashlib.sha256(gold.read_bytes()).hexdigest()==gpin
s=src.read_text();i=s.index("G=np.array(sorted(N))");e={};a=sys.argv[:]
try:
    sys.argv=[a[0],*a[3:]];exec(compile(s[:i],str(src),"exec"),e)
finally:sys.argv=a
N,S=e["N"],e["S"];day=e["day"];G={day(d):v for d,v in json.loads(gold.read_bytes())}
end=day("2022");assert len(G)==4309 and max(G)<end
J=np.array(sorted(N));H=3600;DAY=24*H
f=Path("daily39/private_predictions.npz")
rf="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
assert hashlib.sha256(f.read_bytes()).hexdigest()==rf
t,y,p,q=[np.load(f)[k] for k in ("t","y","prior","additive")];o=t-DAY
assert len(t)==1826 and max(t)<end*DAY
def token(O,N,S,G):
    clock=O//DAY;j=np.searchsorted(J,clock-2,side="right")-1
    if j<6:return None
    d=J[j];K=J[j-6:j+1]
    if clock-d>5 or any(k not in S or k not in G for k in K) or np.any(np.diff(K)>5):return None
    assert max(K)+2<=clock
    u,v,z=[np.log([d[k] for k in K]) for d in (N,S,G)]
    macro=(u+v+z)/3;rot1=u-v;rot2=(u+v)/2-z
    def lag(x,j):return [x[j]-x[j-1],x[j]-x[j-5]]
    return np.r_[clock-d,lag(macro,6),lag(rot1,6),lag(rot2,6),lag(rot1,5),lag(rot2,5)]
R=[token(k,N,S,G) for k in o];ok=np.array([v is not None for v in R])
X=np.array([v if v is not None else np.zeros(11) for v in R])
i=np.flatnonzero(ok)[0]
G0={k:(v if k+2<=o[i]//DAY else 5*v) for k,v in G.items()}
np.testing.assert_equal(token(o[i],N,S,G0),X[i])
cut=day("2019")*DAY;tr=ok&(t<cut-20*DAY);ev=ok&(o>=cut)
P={"TWIN":q};masks={"clock":X[:,:1],"common":X[:,:3],"rotations":X[:,:7],"lagged_rotations":np.c_[X[:,:3],X[:,7:]]}
for k,x in masks.items():
    w=q.copy();Z=x/np.maximum(np.std(x[tr],axis=0),1e-8)
    w[ev]=fit(Z,q,y,tr,ev);P[k]=w
res={}
for k,lo,hi in [("2019","2019","2020"),("2020","2020","2021"),("2021","2021","2022"),("full","2019","2022")]:
    m=(o>=day(lo)*DAY)&(t<day(hi)*DAY)
    yy=y[m];B=(q[m]>p[m])==yy
    _,g=np.unique(o[m].astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)
    N0=np.c_[np.bincount(g,weights=yy),np.bincount(g,weights=~yy)]
    rg=np.random.default_rng(20261215);J0=rg.integers(len(N0),size=(1200,len(N0)));Q=N0[J0].sum(1)
    D={}
    for l,P0 in P.items():
        w=P0[m];h=(w>p[m])==yy;v=h.astype(int)-B.astype(int)
        R=np.c_[np.bincount(g,weights=v*yy),np.bincount(g,weights=v*~yy)]
        delta=100*(R[J0].sum(1)/Q).mean(1)
        D[l]=dict(ba=float((h[yy].mean()+h[~yy].mean())/2),brier=float(np.square(w-yy).mean()),
                  repair=int(sum(h&~B)),harm=int(sum(~h&B)),ci_pp=np.quantile(delta,[.025,.975]).tolist())
    res[k]=dict(n=int(sum(m)),eligible=int(sum(m&ok)),scores=D)
print(json.dumps(dict(pins=[*e["pins"],gpin],reference=rf,train=int(sum(tr)),results=res),indent=2))
