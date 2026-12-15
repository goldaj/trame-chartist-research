import contextlib,hashlib,io,json,sys
from pathlib import Path
import numpy as np
f=Path(sys.argv.pop(1));pin="f585a8b76a727dc7523d39b32fd900e9b49ba20ea80d794c26b742447829b8a1"
assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
V={}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(f.read_text(),str(f),"exec"),V)
t,y,p,q=[V[s] for s in ["t","y","p","q"]]
A=V["A"];K=V["K"];D=V["dec"];Y=V["year"];M=V["M"]
def compute(m,Q):
    p0=p[m];y0=y[m];d=D[m];C=K[m];years=Y[m];months=M[m]
    S=(Q[m]>p0)!=d;possible=A[m]&~C;assert np.all(~S|A[m])
    w=np.where(y0,.5/y0.sum(),.5/(~y0).sum())
    base=float(w@C);actual=float(w@(C^S))
    def take(g):
        return float(np.sort(w[g&possible])[::-1][:int(sum(g&S))].sum())
    c1=base+take(np.ones(len(S),bool))
    c2=base+sum(take(years==a) for a in np.unique(years))
    c3=base+sum(take((months==a)&(d==q)) for a in np.unique(months) for q in (0,1))
    top=np.sort(w[possible])[::-1];full=base+float(top.sum())
    need=np.flatnonzero(base+np.r_[0,np.cumsum(top)]>=.6-1e-14)
    n=None if not len(need) else int(need[0])
    assert full+1e-12>=c1 and c1+1e-12>=c2 and c2+1e-12>=c3 and c3+1e-12>=actual
    return dict(n=len(S),switch_n=int(sum(S)),possible=int(sum(possible)),min_perfect_for_sixty=n,base=base,
               actual=actual,oracle_full=full,budget_only=c1,year_budget=c2,month_side_budget=c3,
               budget_gap_pp=100*(full-c1),allocation_gap_pp=100*(c1-c3),placement_gap_pp=100*(c3-actual))
out={}
for lbl,mask in [("pooled",Y>=2019),("2019",Y==2019),("2020",Y==2020),("2021",Y==2021)]:
    out[lbl]={k:compute(mask,V["PRED"][k]) for k in ("margins","with_recent")}
assert abs(out["pooled"]["margins"]["actual"]-.5539751054005219)<1e-12
print(json.dumps(dict(replay_sha=pin,results=out),indent=2))
