import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize
p,glib=map(Path,sys.argv[1:3])
pins=["78524a74e8a92c48a1512a563596fd4878dadbbc4ea36fb712d7cd3212ddfbcd","a89cd5a1ee110c826cee8986f4a4cefa675e95ccc51c14b00f04405b288e0afa"]
assert [hashlib.sha256(f.read_bytes()).hexdigest() for f in (p,glib)]==pins
D=json.loads(p.read_bytes());rows=D["observations"]
keys=["FXUSDCAD","FXCHFCAD","FXJPYCAD"]
raw=np.asarray([[float(r.get(k,{}).get("v","nan") or "nan") for k in keys] for r in rows])
dates=np.asarray([r["d"] for r in rows],dtype="datetime64[D]")
assert len(rows)==1167 and np.all(np.diff(dates).astype(int)>0) and dates.max()<np.datetime64("2022")
gaps=np.diff(dates).astype(int);valid=np.all(np.isfinite(raw)&(raw>0),axis=1)
origin=np.arange(10,len(rows)-1)
ok=valid[origin[:,None]-np.arange(10,-2,-1)].all(1)&(gaps[origin[:,None]-np.arange(10,-1,-1)]<=5).all(1)
origin=origin[ok];o=dates[origin];t=dates[origin+1];tr=t<np.datetime64("2020")
A0=np.log(raw);u,s,j=A0.T
X={"cad_per_usd":u,"cad_per_chf":s,"cad_per_jpy":j,"chf_per_usd":u-s,"jpy_per_usd":u-j}
src=glib.read_text();i=src.index("def process");k=src.index("def score")
result={}
for key,f in X.items():
    r=np.diff(f);R=r[origin[:,None]-np.arange(10,0,-1)];Y=r[origin]>0
    z=dict(np=np,minimize=minimize,expit=expit,y=Y)
    exec(compile(src[i:k],str(glib),"exec"),z)
    A=np.c_[R[:,-1],R[:,-3:].sum(1),R.sum(1),R.std(1)];V=R[:,-8:]
    W=np.sign(V).astype(int)*(1+(np.abs(V)>np.median(np.abs(V[tr]))))
    F=np.array([z["process"](v) for v in W.tolist()])
    pred={k:z["fit"](v,tr) for k,v in dict(base=A,strict=np.c_[A,F[:,0,0]],free=np.c_[A,F[:,1,0]]).items()}
    pred["constant"]=np.full(len(Y),.5)
    L={}
    for label,lo,hi in [("2020_21","2020","2022"),("2020","2020","2021"),("2021","2021","2022")]:
        m=(o>=np.datetime64(lo))&(t<np.datetime64(hi));y=Y[m];B=(pred["base"][m]>.5)==y
        _,gg=np.unique(o[m].astype("datetime64[M]"),return_inverse=True)
        M=np.c_[np.bincount(gg,weights=y),np.bincount(gg,weights=~y)]
        rg=np.random.default_rng(20261215);J=rg.integers(len(M),size=(1200,len(M)));Q=M[J].sum(1)
        res={}
        for name,P in pred.items():
            w=P[m];c=(w>.5)==y;v=c.astype(int)-B.astype(int)
            U=np.c_[np.bincount(gg,weights=v*y),np.bincount(gg,weights=v*~y)]
            delta=100*(U[J].sum(1)/Q).mean(1)
            res[name]=dict(ba=float((c[y].mean()+c[~y].mean())/2),brier=float(np.square(w-y).mean()),repair=int(sum(c&~B)),harm=int(sum(~c&B)),
               ci_pp=np.quantile(delta,[.025,.975]).tolist())
        L[label]=dict(n=int(sum(m)),equal_prices=int(sum(r[origin][m]==0)),scores=res)
    result[key]=L
print(json.dumps(dict(pins=pins,observed_dates=int(sum(valid)),train=int(sum(tr)),results=result),indent=2))
