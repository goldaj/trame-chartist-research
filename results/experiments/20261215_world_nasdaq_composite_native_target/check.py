from datetime import datetime
import hashlib,json,sys
from pathlib import Path
import numpy as np
from openpyxl import load_workbook
from scipy.special import expit
from scipy.optimize import minimize
p,src=map(Path,sys.argv[1:3])
PIN="8e895553dae7a2c7d0951abbffb50f921b98eeedf1e6766391cba91704d2db3f"
SPIN="a89cd5a1ee110c826cee8986f4a4cefa675e95ccc51c14b00f04405b288e0afa"
assert hashlib.sha256(p.read_bytes()).hexdigest()==PIN and hashlib.sha256(src.read_bytes()).hexdigest()==SPIN
with p.open("rb") as f:
    w=load_workbook(f,read_only=True,data_only=True)
    stream=w["History"].iter_rows(values_only=True)
    assert next(stream)[:2]==("Trade Date","Index Value")
    raw=[(d,x) for d,x,*rest in stream if isinstance(d,datetime)]
assert len(raw)==4539 and all(raw[i][0]>raw[i+1][0] for i in range(len(raw)-1))
export_rows=len(raw)
zero_placeholders=sum(isinstance(x,(int,float)) and x==0 for d,x in raw)
assert all(isinstance(x,(int,float)) and np.isfinite(x) and x>=0 for d,x in raw)
raw=[(d,x) for d,x in raw if x>0]
raw.reverse()
dates=np.array([v[0].date().isoformat() for v in raw],dtype="datetime64[D]")
assert dates[0]>=np.datetime64("2004") and dates[-1]<np.datetime64("2022")
price=np.asarray([v[1] for v in raw]);assert all(np.isfinite(price)&(price>0))
gaps=np.diff(dates).astype(int);r=np.diff(np.log(price))
j=np.arange(10,len(raw)-1);j=j[np.all(gaps[j[:,None]-np.arange(10,-1,-1)]<=5,axis=1)]
R=r[j[:,None]-np.arange(10,0,-1)]
y=r[j]>0;o=dates[j];t=dates[j+1]
rawsrc=src.read_text();i=rawsrc.index("def process");k=rawsrc.index("def score")
S=dict(np=np,minimize=minimize,expit=expit,y=y)
exec(compile(rawsrc[i:k],str(src),"exec"),S)
fit=S["fit"];process=S["process"]
A=np.c_[R[:,-1],R[:,-3:].sum(1),R.sum(1),R.std(1)];V=R[:,-8:]
long=t<np.datetime64("2019");recent=long&(o>=np.datetime64("2014"))
old=np.zeros(len(y),bool);old[np.flatnonzero(t<np.datetime64("2014"))[-sum(recent):]]=True
assert sum(old)==sum(recent) and not np.any(old&recent)
P={}
for label,tr in [("long",long),("recent",recent),("older_matched",old)]:
    cut=np.median(np.abs(V[tr]))
    W=np.sign(V).astype(int)*(1+(np.abs(V)>cut))
    Z=np.array([process(v) for v in W.tolist()])
    pred={k:fit(v,tr) for k,v in dict(base=A,strict=np.c_[A,Z[:,0,0]],free=np.c_[A,Z[:,1,0]]).items()}
    O={}
    for q,lo in [("all_2019_21","2019"),("year_2021","2021")]:
        m=o>=np.datetime64(lo);assert not np.any(m&tr)
        yy=y[m];B=(pred["base"][m]>.5)==yy
        _,g=np.unique(o[m].astype("datetime64[M]"),return_inverse=True)
        N=np.c_[np.bincount(g,weights=yy),np.bincount(g,weights=~yy)]
        rg=np.random.default_rng(20261215);J=rg.integers(len(N),size=(1200,len(N)));Q=N[J].sum(1)
        D={}
        for k,r in pred.items():
            w=r[m];h=(w>.5)==yy;v=h.astype(int)-B.astype(int)
            U=np.c_[np.bincount(g,weights=v*yy),np.bincount(g,weights=v*~yy)]
            delta=100*(U[J].sum(1)/Q).mean(1)
            D[k]=dict(ba=float((h[yy].mean()+h[~yy].mean())/2),brier=float(np.square(w-yy).mean()),
                      repairs=int(sum(h&~B)),harms=int(sum(~h&B)),ci_pp=np.quantile(delta,[.025,.975]).tolist())
        O[q]=dict(n=int(sum(m)),scores=D)
    P[label]=dict(train=int(sum(tr)),results=O)
print(json.dumps(dict(export_rows=export_rows,zero_placeholders=zero_placeholders,daily=len(dates),first=str(dates[0]),last=str(dates[-1]),source=PIN,decoder=SPIN,results=P),indent=2))
