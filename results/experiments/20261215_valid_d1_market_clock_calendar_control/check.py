from pathlib import Path
import hashlib,json,sys
import numpy as np
from research.token_grammar.triscope import fit
f=Path(sys.argv[1]);raw=f.read_bytes();pin="bd7e679b87d7bf01af5774fdaeb76fa08105dc95a696b337587551c142f9a16f"
assert hashlib.sha256(raw).hexdigest()==pin
s=raw.decode();i=s.index('P={"TWIN"')
old=sys.argv[:];V={}
try:
    sys.argv=[old[0],*old[2:]];exec(compile(s[:i],str(f),"exec"),V)
finally:sys.argv=old
o,t,y,p,q,X,tr,ev=[V[k] for k in ("o","t","y","p","q","X","tr","ev")]
DAY=86400
mask=(o>=int(np.datetime64("2019","s").astype(int)))&(t<1640995200)
assert len(y)==1826 and sum(mask)==1095 and sum(tr)==697
D=o//DAY-2;j=(D+3)%7
W=(2+np.where(j>4,j-4,0)).reshape(-1,1).astype(float);A=X[:,:1]
sc=max(np.std(W[tr]),1e-8)
HY=W.copy();HY[ev]=A[ev]
P={}
for name,Z,factor in [("actual",A,max(np.std(A[tr]),1e-8)),("week",W,sc),("hybrid",HY,sc)]:
    w=q.copy();w[ev]=fit(Z/factor,q,y,tr,ev);P[name]=w
same=np.equal(A[:,0],W[:,0]);np.testing.assert_equal(P["week"][same],P["hybrid"][same])
yy=y[mask];B=(q[mask]>p[mask])==yy
_,g=np.unique(o[mask].astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)
N=np.c_[np.bincount(g,weights=yy),np.bincount(g,weights=~yy)]
rg=np.random.default_rng(20261215);J=rg.integers(len(N),size=(1200,len(N)));Q=N[J].sum(1)
D={}
def ba(h,z):return float((h[z].mean()+h[~z].mean())/2)
for k,p0 in [("TWIN",q),*P.items()]:
    w=p0[mask];h=(w>p[mask])==yy;v=h.astype(int)-B.astype(int)
    R=np.c_[np.bincount(g,weights=v*yy),np.bincount(g,weights=v*~yy)]
    delta=100*(R[J].sum(1)/Q).mean(1)
    D[k]=dict(ba=ba(h,yy),brier=float(np.square(w-yy).mean()),repair=int(sum(h&~B)),harm=int(sum(~h&B)),
       ci_pp=np.quantile(delta,[.025,.975]).tolist(),oracle=ba(h|B,yy))
assert (D["actual"]["repair"],D["actual"]["harm"])==(44,33)
diff=(P["week"]>p)!=(P["hybrid"]>p)
assert not np.any(diff&same)
print(json.dumps(dict(n=int(sum(mask)),different_age=int(sum(ev&~same)),direction_switched=int(sum(diff&ev)),scores=D),indent=2))
