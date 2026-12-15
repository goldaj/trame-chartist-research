import contextlib,hashlib,io,json,sys
from pathlib import Path
import numpy as np
B=Path(sys.argv.pop(1));V=Path(sys.argv.pop(1))
pins=["e67e65c4073f7fd41a8b98b015cc8ec4c652fc212787d009f43ad2241a97d97e","f9f340d732bf81391a97edc16fc785baefd6a6e9e46baeaa4d40edbaa210b61f"]
assert [hashlib.sha256(x.read_bytes()).hexdigest() for x in [B,V]]==pins
X={};Z={}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(B.read_text(),str(B),"exec"),X)
    exec(compile(V.read_text(),str(V),"exec"),Z)
t,y,p,q=[X[k] for k in ("t","y","p","q")]
for k in ["t","y","p","q"]:np.testing.assert_equal(X[k],Z[k])
assert len(t)==1826 and abs(X["W"]["mirror"]["ba"]-.5294448084820356)<1e-12
side=q>p;K=side==y;N=["direct","same_neighbours_no_mirror","mirror"]
F=(np.column_stack([X["P"][k] for k in N])>p[:,None])!=side[:,None];H=F^K[:,None]
E=Z["R"].any(1);m0=t.astype("datetime64[s]").astype("datetime64[M]");year=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
assert not np.any(E&K)
out={}
for lbl,mask in [("all",np.ones(len(t),bool)),("2019",year==2019),("2020",year==2020),("2021",year==2021)]:
    M=m0[mask];B=side[mask];Y=y[mask];k=K[mask];e=E[mask];f=F[mask];U=~k&~e;g=H[mask]
    w=np.where(Y,.5/Y.sum(),.5/(~Y).sum());base=float(w@k);menu=float(w@(k|e));gain=w*U
    r=f&U[:,None];ob=gain@f
    R=np.zeros((512,3));rng=np.random.default_rng(20261215)
    for mo in np.unique(M):
        for s in (False,True):
            J=np.flatnonzero((M==mo)&(B==s))
            if not len(J):continue
            f0=f[J];g0=gain[J];P=np.array([g0@np.roll(f0,z,axis=0) for z in range(len(J))])
            R+=P[rng.integers(len(J),size=len(R))]
    out[lbl]=dict(n=len(k),TWIN=base,oracle6=menu,n_switch=f.sum(0).tolist(),
        novel_repairs=r.sum(0).tolist(),exclusive_novel=(r&(r.sum(1)==1)[:,None]).sum(0).tolist(),
        inverse_vs_same=int(sum(f[:,2]!=f[:,1])),
        inverse_repairs_same=int(sum(g[:,2]&~g[:,1])),inverse_harms_same=int(sum(~g[:,2]&g[:,1])),
        oracle=(menu+ob).tolist(),oracle_joint=menu+float(gain@f.any(1)),
        placebo_ge=(R>=ob[None,:]-1e-12).sum(0).tolist(),placebo_median=np.median(R,axis=0).tolist(),
        novel_by_base_side={str(int(s)):r[B==s].sum(0).tolist() for s in (False,True)})
print(json.dumps(dict(pins=pins,arms=N,report=out),indent=2))
