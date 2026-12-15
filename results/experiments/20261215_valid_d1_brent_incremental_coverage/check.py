import contextlib,hashlib,io,json,sys
from pathlib import Path
import numpy as np
B=Path(sys.argv.pop(1));V=Path(sys.argv.pop(1));arc=sys.argv.pop(1)
pins=["b47c6918d87712dc54c4a65f55f6db10e2b5aec8a7f2648ff6767fecf3546c60","f9f340d732bf81391a97edc16fc785baefd6a6e9e46baeaa4d40edbaa210b61f"]
assert [hashlib.sha256(x.read_bytes()).hexdigest() for x in [B,V]]==pins
z={}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(V.read_text(),str(V),"exec"),z)
old=sys.argv;sys.argv=[old[0],arc];b={}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(B.read_text(),str(B),"exec"),b)
sys.argv=old
t,y,p,q=[b[k] for k in ["t","y","p","q"]]
for k in ["t","y","p","q"]:np.testing.assert_equal(b[k],z[k])
assert len(t)==1826 and abs(b["metrics"]["safe_age_plus_brent"]["ba"]-.5418158516850515)<1e-12
side=q>p;K=side==y;F=(b["pred"][:,1:3]>p[:,None])!=side[:,None]
E=z["R"].any(1);m0=t.astype("datetime64[s]").astype("datetime64[M]");year=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
assert not np.any(E&K)
out={}
for lbl,mask in [("all",np.ones(len(t),bool)),("2019",year==2019),("2020",year==2020),("2021",year==2021)]:
    M=m0[mask];B=side[mask];Y=y[mask];k=K[mask];e=E[mask];f=F[mask];U=~k&~e
    w=np.where(Y,.5/Y.sum(),.5/(~Y).sum());base=float(w@k);menu=float(w@(k|e))
    gain=w*U
    A=U&f[:,0];Z=U&f[:,1];S=f[:,0]!=f[:,1]
    obs=float(gain@f.any(1));runs=np.zeros(512)
    rng=np.random.default_rng(20261215)
    for mo in np.unique(M):
        for s in (False,True):
            g=np.flatnonzero((M==mo)&(B==s))
            if not len(g):continue
            R=f[g].any(1);Q=gain[g]
            t0=np.array([Q@np.roll(R,j) for j in range(len(g))])
            runs+=t0[rng.integers(len(t0),size=len(runs))]
    out[lbl]=dict(n=len(k),TWIN=base,menu6=menu,plus_age=menu+float(w@A),plus_price_arm=menu+float(w@Z),
        plus_both=menu+obs,corrections_new_age=int(sum(A)),corrections_new_price_arm=int(sum(Z)),
        corrections_new_price_only_vs_age=int(sum(Z&~A)),corrections_new_age_only_vs_price=int(sum(A&~Z)),
        arms_disagree=int(sum(S)),placebo_ge=int(sum(runs>=obs-1e-12)),
        placebo_gain_ci=np.quantile(runs,[.025,.5,.975]).tolist())
print(json.dumps(dict(pins=pins,reports=out),indent=2))
