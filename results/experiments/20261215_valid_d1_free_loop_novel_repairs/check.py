import contextlib,hashlib,io,json,sys
from pathlib import Path
import numpy as np
B=Path(sys.argv.pop(1));V=Path(sys.argv.pop(1))
pins=["888e6476b3aad61c64bb40a8dac893ecd717f34183aeade26d45af3179d0b21e","f9f340d732bf81391a97edc16fc785baefd6a6e9e46baeaa4d40edbaa210b61f"]
assert [hashlib.sha256(x.read_bytes()).hexdigest() for x in [B,V]]==pins
z={}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(V.read_text(),str(V),"exec"),z)
b={}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(B.read_text(),str(B),"exec"),b)
t,y,p,q=[b[k] for k in ["t","y","p","q"]]
for k in ["t","y","p","q"]:np.testing.assert_equal(b[k],z[k])
assert len(t)==1826 and abs(b["res"]["free"]["ba"]-.5319844232136113)<1e-12
side=q>p;K=side==y;N=["returns","free","rotation_free"]
F=(np.column_stack([b["out"][k] for k in N])>p[:,None])!=side[:,None]
E=z["R"].any(1);m0=t.astype("datetime64[s]").astype("datetime64[M]");year=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
assert not np.any(E&K)
out={}
for lbl,mask in [("all",np.ones(len(t),bool)),("2019",year==2019),("2020",year==2020),("2021",year==2021)]:
    M=m0[mask];B=side[mask];Y=y[mask];k=K[mask];e=E[mask];f=F[mask];U=~k&~e
    w=np.where(Y,.5/Y.sum(),.5/(~Y).sum());base=float(w@k);menu=float(w@(k|e));gain=w*U
    r=f&U[:,None];ob=gain@f;Q=[]
    runs=np.zeros((512,3));rng=np.random.default_rng(20261215)
    for mo in np.unique(M):
        for s in (False,True):
            J=np.flatnonzero((M==mo)&(B==s))
            if not len(J):continue
            R=f[J];G=gain[J];budget=int(sum(R[:,2]))
            Q.append([np.sort(G[R[:,k]])[::-1][:budget].sum() for k in range(3)])
            P=np.array([G@np.roll(R,j,axis=0) for j in range(len(J))])
            runs+=P[rng.integers(len(J),size=len(runs))]
    out[lbl]=dict(n=len(k),base=base,oracle6=menu,n_switch=f.sum(0).tolist(),
        novel_repairs=r.sum(0).tolist(),exclusive_novel=(r&(r.sum(1)==1)[:,None]).sum(0).tolist(),
        shared_repairs_free_rotation=int(sum(r[:,1]&r[:,2])),
        shared_harms_free_rotation=int(sum(f[:,1]&f[:,2]&k)),
        oracle=(menu+ob).tolist(),oracle_matched_rotation_budget=(menu+np.sum(Q,axis=0)).tolist(),
        all_arms_oracle=menu+float(gain@f.any(1)),
        placebo_ge=(runs>=ob[None,:]-1e-12).sum(0).tolist(),
        placebo_median=np.median(runs,axis=0).tolist())
print(json.dumps(dict(pins=pins,arms=N,report=out),indent=2))
