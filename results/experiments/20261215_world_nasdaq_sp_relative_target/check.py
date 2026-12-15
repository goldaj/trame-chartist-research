import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize
h,g=map(Path,sys.argv[1:3])
old="0efe2cb7f39cc3572b76c392ba3c3a21037b2498522180357cf3d3c702d1ec74"
gld="a89cd5a1ee110c826cee8986f4a4cefa675e95ccc51c14b00f04405b288e0afa"
assert hashlib.sha256(h.read_bytes()).hexdigest()==old and hashlib.sha256(g.read_bytes()).hexdigest()==gld
s=h.read_text();i=s.index("G=np.array(sorted(N))")
D={};prev=sys.argv[:]
try:
    sys.argv=[prev[0],*prev[3:]];exec(compile(s[:i],str(h),"exec"),D)
finally:sys.argv=prev
N,S=D["N"],D["S"];d=np.array(sorted(N));step=np.diff(d)
x=np.log([N[i] for i in d]);z=np.array([np.log(S[i]) if i in S else np.nan for i in d])
k=np.arange(10,len(d)-1);keep=np.all(step[k[:,None]-np.arange(10,-1,-1)]<=5,axis=1)
support=np.isfinite(z[k[:,None]-np.arange(10,-2,-1)]).all(1);k=k[keep&support]
o=d[k].astype("datetime64[D]");t=d[k+1].astype("datetime64[D]")
assert o.max()<t.max()<np.datetime64("2022")
tr=(o>=np.datetime64("2017"))&(t<np.datetime64("2019"))
raw=g.read_text();i=raw.index("def process");j=raw.index("def score")
result={}
for key,f in {"comp":x,"sp500":z,"relative":x-z}.items():
    r=np.diff(f);R=r[k[:,None]-np.arange(10,0,-1)];Y=r[k]>0
    assert np.isfinite(R).all()
    G=dict(np=np,minimize=minimize,expit=expit,y=Y)
    exec(compile(raw[i:j],str(g),"exec"),G)
    fit=G["fit"];process=G["process"]
    A=np.c_[R[:,-1],R[:,-3:].sum(1),R.sum(1),R.std(1)];V=R[:,-8:]
    a=np.sign(V).astype(int)*(1+(np.abs(V)>np.median(np.abs(V[tr]))))
    F=np.array([process(v) for v in a.tolist()])
    pred={k:fit(v,tr) for k,v in dict(base=A,strict=np.c_[A,F[:,0,0]],free=np.c_[A,F[:,1,0]]).items()}
    pred["constant"]=np.full(len(Y),.5)
    L={}
    for label,lo in [("2019_21","2019"),("2021","2021")]:
        mask=o>=np.datetime64(lo);y=Y[mask];B=(pred["base"][mask]>.5)==y
        _,gg=np.unique(o[mask].astype("datetime64[M]"),return_inverse=True)
        M=np.c_[np.bincount(gg,weights=y),np.bincount(gg,weights=~y)]
        rg=np.random.default_rng(20261215);J=rg.integers(len(M),size=(1200,len(M)));Q=M[J].sum(1)
        res={}
        for name,P in pred.items():
            w=P[mask];c=(w>.5)==y;v=c.astype(int)-B.astype(int)
            U=np.c_[np.bincount(gg,weights=v*y),np.bincount(gg,weights=v*~y)]
            delta=100*(U[J].sum(1)/Q).mean(1)
            res[name]=dict(ba=float((c[y].mean()+c[~y].mean())/2),brier=float(np.square(w-y).mean()),repair=int(sum(c&~B)),harm=int(sum(~c&B)),
               ci_pp=np.quantile(delta,[.025,.975]).tolist())
        L[label]=dict(n=int(sum(mask)),scores=res)
    result[key]=L
print(json.dumps(dict(train=int(sum(tr)),parents=[old,gld],results=result),indent=2))
