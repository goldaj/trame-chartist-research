from datetime import datetime
import hashlib,json,sys,csv
from pathlib import Path
import numpy as np
from openpyxl import load_workbook
from research.token_grammar.triscope import fit
DAY=86400;H=3600
n,s=map(Path,sys.argv[1:3])
pins=["8e895553dae7a2c7d0951abbffb50f921b98eeedf1e6766391cba91704d2db3f",
      "6bd237336890067e23a4b81fb0b690a6b955477b74f0e71488859452ac27f450"]
assert [hashlib.sha256(v.read_bytes()).hexdigest() for v in (n,s)]==pins
def day(x):return int(np.datetime64(x,"D").astype(int))
end=day("2022")
with n.open("rb") as f:
    rows=load_workbook(f,read_only=True,data_only=True)["History"].iter_rows(values_only=True)
    assert next(rows)[:2]==("Trade Date","Index Value")
    N={day(k.date()):float(v) for k,v,*_ in rows if isinstance(k,datetime) and v>0}
assert len(N)==4530 and max(N)<end
S={}
for line in csv.DictReader(s.open()):
    d=day(line["observation_date"])
    assert d<end
    try:v=float(line["SP500"])
    except ValueError:continue
    if np.isfinite(v) and v>0:S[d]=v
G=np.array(sorted(N))
f=Path("exotic54/private_predictions.npz")
rf="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
assert hashlib.sha256(f.read_bytes()).hexdigest()==rf
t,y,p,q=[np.load(f)[k] for k in ("t","y","prior","cut")];o=t-H
assert len(t)==43800 and max(t)<end*DAY
def token(O,N,S):
    clock=O//DAY
    j=np.searchsorted(G,clock-2,side="right")-1
    if j<6:return None
    d=G[j];K=G[j-6:j+1]
    if clock-d>5 or any(k not in S for k in K) or np.any(np.diff(K)>5):return None
    assert max(K)+2<=clock
    u,v=[np.log([d[k] for k in K]) for d in (N,S)]
    u0=(u+v)/2;u1=u-v
    return np.r_[clock-d,(O-(d+2)*DAY)/DAY,u0[-1]-u0[-2],u0[-1]-u0[-6],
         np.sign(u1[-1]-u1[-2]),np.sign(u1[-1]-u1[-6]),
         np.sign(u1[-2]-u1[-3]),np.sign(u1[-2]-u1[-7])]
memo={int(k):token(k*DAY,N,S) for k in np.unique(o//DAY)}
ok=np.asarray([memo[k] is not None for k in o//DAY]);Z=np.array([memo[k] if memo[k] is not None else np.zeros(8) for k in o//DAY])
i=np.flatnonzero(ok)[0]
N0={k:(v if k+2<=o[i]//DAY else 5*v) for k,v in N.items()}
np.testing.assert_equal(token(o[i]//DAY*DAY,N0,S),Z[i])
Z[:,1]+=(o%DAY)/DAY*ok
cut=int(np.datetime64("2019","s").astype(int))
tr=ok&(t<cut-48*H);ev=ok&(o>=cut)
P={"CUT":q};masks={"clock":Z[:,:2],"common":Z[:,:4],"relative":Z[:,:6],"lagged_relative":np.c_[Z[:,:4],Z[:,6:]]}
for k,x in masks.items():
    w=q.copy();X=x/np.maximum(np.std(x[tr],axis=0),1e-8)
    w[ev]=fit(X,q,y,tr,ev);P[k]=w
res={}
for k,lo,hi in [("2019","2019","2020"),("2020","2020","2021"),("2021","2021","2022"),("full","2019","2022")]:
    m=(o>=int(np.datetime64(lo,"s").astype(int)))&(o<int(np.datetime64(hi,"s").astype(int)))
    yy=y[m];B=(q[m]>p[m])==yy
    _,g=np.unique(o[m]//604800,return_inverse=True)
    N0=np.c_[np.bincount(g,weights=yy),np.bincount(g,weights=~yy)]
    rg=np.random.default_rng(20261215);J=rg.integers(len(N0),size=(1200,len(N0)));Q=N0[J].sum(1)
    D={}
    for l,P0 in P.items():
        w=P0[m];h=(w>p[m])==yy;v=h.astype(int)-B.astype(int)
        R=np.c_[np.bincount(g,weights=v*yy),np.bincount(g,weights=v*~yy)]
        delta=100*(R[J].sum(1)/Q).mean(1)
        D[l]=dict(ba=float((h[yy].mean()+h[~yy].mean())/2),brier=float(np.square(w-yy).mean()),
                  repair=int(sum(h&~B)),harm=int(sum(~h&B)),ci_pp=np.quantile(delta,[.025,.975]).tolist())
    res[k]=dict(n=int(sum(m)),eligible=int(sum(m&ok)),scores=D)
print(json.dumps(dict(pins=pins,reference=rf,train=int(sum(tr)),results=res),indent=2))
