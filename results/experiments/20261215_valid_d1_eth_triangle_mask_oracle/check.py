import contextlib,hashlib,io,json,sys
from pathlib import Path
import numpy as np
B=Path(sys.argv.pop(1));V=Path(sys.argv.pop(1));sources=[sys.argv.pop(1),sys.argv.pop(1)]
pins=["ff42fb3dafba8d65d7f94a07d604ec0dc8d25b370054453a59267019b60c66f9","f9f340d732bf81391a97edc16fc785baefd6a6e9e46baeaa4d40edbaa210b61f"]
assert [hashlib.sha256(x.read_bytes()).hexdigest() for x in [B,V]]==pins
z={}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(V.read_text(),str(V),"exec"),z)
old=sys.argv;sys.argv=[old[0],*sources];b={}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(B.read_text(),str(B),"exec"),b)
sys.argv=old
t,y,p,q=[b[k] for k in ["t","y","p","q"]]
for k in ["t","y","p","q"]:np.testing.assert_equal(b[k],z[k])
assert len(t)==1826 and abs(b["res"]["residual"]["ba"]-.5270469873978634)<1e-12
side=q>p;K=side==y;F=np.c_[b["W"]["mask"],b["W"]["residual"]]>p[:,None];F=F!=side[:,None];A=b["test"]
E=z["R"].any(1);m0=t.astype("datetime64[s]").astype("datetime64[M]");year=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
assert not np.any(E&K)
out={}
for lbl,mask in [("all",np.ones(len(t),bool)),("2019",year==2019),("2020",year==2020),("2021",year==2021)]:
    M=m0[mask];B=side[mask];Y=y[mask];k=K[mask];e=E[mask];f=F[mask];a=A[mask];U=~k&~e
    w=np.where(Y,.5/Y.sum(),.5/(~Y).sum());base=float(w@k);menu=float(w@(k|e));gain=w*U
    r0=U&f[:,0];r1=U&f[:,1];both=(r0|r1)
    runs=np.zeros(512);rng=np.random.default_rng(20261215);obs=float(w@both)
    for mo in np.unique(M):
        for s in (False,True):
            for m in (False,True):
                J=np.flatnonzero((M==mo)&(B==s)&(a==m))
                if not len(J):continue
                P=f[J].any(1);Q=gain[J]
                x=np.array([Q@np.roll(P,j) for j in range(len(P))])
                runs+=x[rng.integers(len(x),size=len(runs))]
    out[lbl]=dict(n=len(k),present=int(sum(a)),base=base,oracle6=menu,mask_only=menu+float(w@r0),residual_only=menu+float(w@r1),
        both=menu+obs,both_strict_presence=menu+float(w@(both&a)),observed_mask=float(w@(k^f[:,0])),
        observed_residual=float(w@(k^f[:,1])),observed_residual_strict=f"{float(w@(k^(f[:,1]&a))):.12f}",
        potential_total=int(sum(both)),potential_present=int(sum(both&a)),
        residual_only_present=int(sum(r1&~r0&a)),residual_only_absent=int(sum(r1&~r0&~a)),
        mask_only_present=int(sum(r0&~r1&a)),mask_only_absent=int(sum(r0&~r1&~a)),
        placebo_ge=int(sum(runs>=obs-1e-12)),placebo_gain_q=np.quantile(runs,[.025,.5,.975]).tolist())
print(json.dumps(dict(pins=pins,reports=out),indent=2))
