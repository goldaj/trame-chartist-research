from datetime import datetime
import hashlib,json,sys
from pathlib import Path
import numpy as np
from openpyxl import load_workbook
from scipy.special import expit
from scipy.optimize import minimize
cf,nf,g=map(Path,sys.argv[1:4])
pins=["8e895553dae7a2c7d0951abbffb50f921b98eeedf1e6766391cba91704d2db3f",
      "b200656f995f9b833f2368957121ed56a19a906c2565355506421d95d489a6d2",
      "a89cd5a1ee110c826cee8986f4a4cefa675e95ccc51c14b00f04405b288e0afa"]
assert [hashlib.sha256(v.read_bytes()).hexdigest() for v in (cf,nf,g)]==pins
def load(f):
    with f.open("rb") as h:
        rows=load_workbook(h,read_only=True,data_only=True)["History"].iter_rows(values_only=True)
        assert next(rows)[:2]==("Trade Date","Index Value")
        x=[(d.date().isoformat(),x) for d,x,*rest in rows if isinstance(d,datetime)]
    assert len(set(d for d,v in x))==len(x) and all(0<=v and np.isfinite(v) for d,v in x)
    assert min(d for d,v in x)>="2004-01-01" and max(d for d,v in x)<"2022-01-01"
    return dict((d,v) for d,v in x if v>0),len(x)
N,n_rows=load(nf);C,c_rows=load(cf)
D=sorted(N.keys()|C.keys());d=np.array(D,dtype="datetime64[D]");step=np.diff(d).astype(int)
r0=np.array([(np.log(N[t]) if t in N else np.nan) for t in D]);r1=np.array([(np.log(C[t]) if t in C else np.nan) for t in D])
j=np.arange(10,len(d)-1);keep=(np.all(step[j[:,None]-np.arange(10,-1,-1)]<=5,axis=1)&
    np.isfinite(r0[j[:,None]-np.arange(10,-2,-1)]).all(1)&np.isfinite(r1[j[:,None]-np.arange(10,-2,-1)]).all(1));j=j[keep]
o=d[j];t=d[j+1];assert max(t)<np.datetime64("2022")
long=t<np.datetime64("2019");recent=long&(o>=np.datetime64("2014"))
s=g.read_text();i=s.index("def process");k=s.index("def score")
result={}
for key,f in {"NDX":r0,"COMP":r1,"NDX_COMP":r0-r1}.items():
    r=np.diff(f);R=r[j[:,None]-np.arange(10,0,-1)];Y=r[j]>0
    assert np.isfinite(R).all()
    z=dict(np=np,minimize=minimize,expit=expit,y=Y)
    exec(compile(s[i:k],str(g),"exec"),z)
    A=np.c_[R[:,-1],R[:,-3:].sum(1),R.sum(1),R.std(1)];V=R[:,-8:]
    out={}
    for train,tr in [("long",long),("recent",recent)]:
        W=np.sign(V).astype(int)*(1+(np.abs(V)>np.median(np.abs(V[tr]))))
        F=np.array([z["process"](v) for v in W.tolist()])
        pred={k:z["fit"](v,tr) for k,v in dict(base=A,strict=np.c_[A,F[:,0,0]],free=np.c_[A,F[:,1,0]]).items()}
        L={}
        for label,lo in [("2019_21","2019"),("2021","2021")]:
            m=o>=np.datetime64(lo);y=Y[m];B=(pred["base"][m]>.5)==y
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
            L[label]=dict(n=int(sum(m)),scores=res)
        out[train]=dict(n=int(sum(tr)),results=L)
    result[key]=out
print(json.dumps(dict(pins=pins,n_raw=n_rows,c_raw=c_rows,n_pos=len(N),c_pos=len(C),common=len(N.keys()&C.keys()),results=result),indent=2))
