from pathlib import Path
import hashlib,json,sys
import numpy as np
from research.token_grammar.triscope import fit
f=Path(sys.argv[1]);pin="bd167f3e20d90152fa711956f2999de1a26e5a5026d981968959cbe64145bee9"
assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
src=f.read_text();i=src.index("t=np.array(sorted(D))")
V={};old=sys.argv;sys.argv=[old[0],old[2]]
exec(compile(src[:i],str(f),"exec"),V)
sys.argv=old
Z=V["D"];H=3600;DAY=24*H;end=1640995200
g=Path(sys.argv[3]);ph="202f2110fddebb8715eccba3d9f5a7acdb54822f4f32814c7e0b8c106e0c969d"
assert hashlib.sha256(g.read_bytes()).hexdigest()==ph
s=g.read_text();i=s.index('d=feed(C,"BTCUSDT")')
U={};sys.argv=[old[0],old[4],old[4]]
exec(compile(s[:i],str(g),"exec"),U)
sys.argv=old
B=U["feed"](Path(old[4]),"BTCUSDT")
D={}
for j in range(1577836800+DAY,end,DAY):
    if all(k in B for k in range(j-23*H,j+1,H)):D[j]=B[j]
r=Path("exotic54/private_predictions.npz");rf="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
assert hashlib.sha256(r.read_bytes()).hexdigest()==rf
t,y,p,q=[np.load(r)[j] for j in ("t","y","prior","cut")];o=t-H
assert t.max()<end and len(t)==43800
def token(O,D,Z,lag):
    anchor=(O//DAY-lag)*DAY;keys=anchor-DAY*np.arange(20,-1,-1)
    assert keys[-1]<=O-DAY
    if not all(k in D and k in Z for k in keys):return None
    d,z=[np.log([A[k] for k in keys]) for A in (D,Z)]
    def f(x):return x[-1]-x[-1-np.array([1,5,20])]
    B=f(d);A=f(z);v=z-d
    return np.r_[B,A,np.mean(np.sign(v[-1]-v[:-1])),
        np.sign(A*B),np.sign(v[-1]-v[-6])]
Ar=[token(k,D,Z,1) for k in o];Lr=[token(k,D,Z,2) for k in o]
ok=np.array([a is not None and b is not None for a,b in zip(Ar,Lr)])
A=np.array([a if a is not None else np.zeros(11) for a in Ar]);L=np.array([a if a is not None else np.zeros(11) for a in Lr])
j=np.flatnonzero(ok)[0]
DD={k:(v if k<=o[j]-DAY else 2*v) for k,v in D.items()}
np.testing.assert_equal(token(o[j],DD,Z,1),Ar[j])
tr=ok&(t<1609459200-DAY);good=ok&(o>=1609459200)
assert sum(tr)>=90 and good.any()
P={"CUT":q};labels={"btc":A[:,:3],"both":A[:,:6],"relative":A,"lag_relative":np.c_[A[:,:6],L[:,6:]]}
for k,M in labels.items():
    w=q.copy();w[good]=fit(M,q,y,tr,good);P[k]=w
S={}
for name,low,hi in [("S1","2021","2021-07-01"),("S2","2021-07-01","2022")]:
    m=(o>=int(np.datetime64(low,"s").astype(int)))&(o<int(np.datetime64(hi,"s").astype(int)))
    Y=y[m];B0=(q[m]>p[m])==Y
    _,g=np.unique(o[m]//(7*DAY),return_inverse=True)
    D0=np.c_[np.bincount(g,weights=Y),np.bincount(g,weights=~Y)]
    rng=np.random.default_rng(20261215);ix=rng.integers(len(D0),size=(2000,len(D0)));z=D0[ix].sum(1)
    Q={}
    for k,W in P.items():
        w=W[m];h=(w>p[m])==Y;v=h.astype(int)-B0.astype(int)
        N=np.c_[np.bincount(g,weights=v*Y),np.bincount(g,weights=v*~Y)]
        d=100*(N[ix].sum(1)/z).mean(1)
        Q[k]=dict(ba=float((h[Y].mean()+h[~Y].mean())/2),brier=float(np.square(w-Y).mean()),
                  repairs=int(sum(h&~B0)),harms=int(sum(~h&B0)),ci_pp=np.quantile(d,[.025,.975]).tolist())
    S[name]=dict(n=int(sum(m)),eligible=int(sum(m&ok)),scores=Q)
print(json.dumps(dict(source_pins={"zec":V["pins"],"btc":U["pins"],"loader_zec":pin,"loader_btc":ph,"cut":rf},train=int(sum(tr)),results=S),indent=2))
