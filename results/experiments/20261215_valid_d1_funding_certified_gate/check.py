from pathlib import Path
import contextlib,hashlib,io,json,sys
import numpy as np
B=Path(sys.argv[1]);G=Path(sys.argv[2])
pins=["b3b154e6e14ee9520e5d959d2028a0a2c4b1b72636d6946fca2f16daafccf023","6a68abaa94a1be765da040f3d38c6f203cbd106ac98dfec4b8f8177075945ebe"]
assert [hashlib.sha256(f.read_bytes()).hexdigest() for f in [B,G]]==pins
X={}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(B.read_text(),str(B),"exec"),X)
args=sys.argv;sys.argv=[args[0],args[1]]
Q={}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(G.read_text(),str(G),"exec"),Q)
sys.argv=args
stamp=X["stamp"];o=X["o"];te=X["te"];y=X["y"][te];q=X["q"][te];prior=X["p"][te]
base=q>prior;k=base==y;P=X["W"]["joint_ranks"][te];S=(P>prior)!=base
DAY=24*3600000
days=np.arange(stamp("2021"),stamp("2022"),DAY);idx=np.searchsorted(days,o[te])
assert np.array_equal(days[idx],o[te]) and len(days)==len(Q["robust"])
A=Q["robust"][idx];N=Q["opp"](Q["a"])[idx]
assert np.all(~A|N)
w=np.where(y,.5/y.sum(),.5/(~y).sum());start=float(w@k)
out={}
for lbl,mask in [("certified",A),("not_certified",N&~A),("other",~N),("all",np.ones(len(A),bool))]:
    u=S&mask
    f=u&~k;harm=u&k;h=k^u
    out[lbl]=dict(n=int(sum(mask)),all_twin_errors=int(sum(mask&~k)),switch=int(sum(u)),repair=int(sum(f)),harm=int(sum(harm)),
        oracle=start+float(w@f),gated_ba=float(w@h),gated_brier=float(np.square(np.where(mask,P,q)-y).mean()))
bp=out["certified"]["gated_ba"]
quarters=o[te].astype("datetime64[ms]").astype("datetime64[M]").astype(int)//3
gates=np.repeat(start,512);rng=np.random.default_rng(20261215);v=w*(1-2*k.astype(int))
for mo in np.unique(quarters):
    for side in (False,True):
        J=np.flatnonzero((quarters==mo)&(base==side)&S)
        if not len(J):continue
        pos=np.array([v[J]@np.roll(A[J],j) for j in range(len(J))])
        gates+=pos[rng.integers(len(J),size=len(gates))]
assert abs(out["all"]["gated_ba"]-.5362752204905159)<1e-12
print(json.dumps(dict(pins=pins,base=start,arms=out,placebo_ge=int(sum(gates>=bp-1e-12)),
    placebo_ci=np.quantile(gates,[.025,.5,.975]).tolist()),indent=2))
