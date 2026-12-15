import contextlib,hashlib,io,json,sys
from pathlib import Path
import numpy as np
B=Path(sys.argv.pop(1));F=Path(sys.argv.pop(1));V=Path(sys.argv.pop(1));ba=sys.argv.pop(1);fa=sys.argv.pop(1)
pins=["b47c6918d87712dc54c4a65f55f6db10e2b5aec8a7f2648ff6767fecf3546c60","1e30ad1a1e8dc035f3f8e8cc9ca626aee1ad7a9a96f020ca70833333decabac0","f9f340d732bf81391a97edc16fc785baefd6a6e9e46baeaa4d40edbaa210b61f"]
assert [hashlib.sha256(x.read_bytes()).hexdigest() for x in [B,F,V]]==pins
def run(f,args=None):
    old=sys.argv
    if args is not None:sys.argv=[old[0],*args]
    b={}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(f.read_text(),str(f),"exec"),b)
    sys.argv=old
    return b
Z=run(V);A=run(B,[ba]);C=run(F,[fa])
t,y,p,q=[A[k] for k in ("t","y","p","q")]
for k in ["t","y","p","q"]:
    np.testing.assert_equal(A[k],Z[k]);np.testing.assert_equal(A[k],C[k])
assert len(t)==1826 and abs(C["metrics"]["age_fx_rank"]["ba"]-.534020821341211)<1e-12
side=q>p;K=side==y;B0=A["pred"][:,2]>p;F0=C["pred"][:,2]>p;F1=C["pred"][:,3]>p
np.testing.assert_equal(F0,C["pred"][:,1]>p)
F=np.c_[B0,F0,F1]!=side[:,None];E=Z["R"].any(1)
av=np.c_[A["m"],C["m"],C["m"]];S=F&av;two=av[:,0].astype(int)+2*av[:,1].astype(int)
m0=t.astype("datetime64[s]").astype("datetime64[M]")
weight=np.where(y,.5/y.sum(),.5/(~y).sum());U=~K&~E
novel=F&U[:,None];strict=S&U[:,None]
base=float(weight@K);mx=float(weight@(K|E));bo=float(weight@(strict.any(1)))
cost=weight*U;rng=np.random.default_rng(20261215);runs=np.zeros(512)
for mo in np.unique(m0):
    for side0 in (False,True):
        for k in range(4):
            i=np.flatnonzero((m0==mo)&(side==side0)&(two==k))
            if not len(i):continue
            R=S[i].any(1);c=cost[i]
            w=[c@np.roll(R,j) for j in range(len(i))]
            runs+=np.asarray(w)[rng.integers(len(w),size=len(runs))]
O=dict(n=len(y),pins=pins,ids=["brent","fx_change","fx_rank"],base=base,oracle6=mx,oracle_full_unrestricted=mx+float(weight@novel.any(1)),
       oracle_full_available=mx+bo,novel_per_arm=novel.sum(0).tolist(),novel_available_per_arm=strict.sum(0).tolist(),
       novel_union=int(sum(strict.any(1))),overlap_novel_across_sources=int(sum(strict[:,0]&strict[:,1:].any(1))),
       all_switch_intersection_cross_source=int(sum(S[:,0]&S[:,1:].any(1))),strict_switch_counts=S.sum(0).tolist(),
       novel_exclusives=(strict&(strict.sum(1)==1)[:,None]).sum(0).tolist(),
       oracle_each_available=(mx+weight@strict).tolist(),placebo_ge=int(sum(runs>=bo-1e-12)),
       placebo_quantiles=np.quantile(runs,[.025,.5,.975]).tolist())
print(json.dumps(O,indent=2))
