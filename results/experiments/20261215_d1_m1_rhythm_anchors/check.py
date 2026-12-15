from pathlib import Path
import hashlib,sys,json
import numpy as np
from research.token_grammar.triscope import fit
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="e1d741f51e7b66f0d5cdd997f9eda406bc12a54e10197cf281a6ba1ad37ca3aa"
s=src.read_text();scope={}
exec(compile(s[:s.index('f=Path("exotic54/')],str(src),'exec'),scope)
A=scope['A'];D=86400
f=Path("daily39/private_predictions.npz");pin="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
with np.load(f) as z:t,y,p,q=[z[k] for k in ('t','y','prior','additive')]
assert len(t)==1826 and t.max()<1640995200 and np.all(t%D==0)
o=t-D
def token(a,rows):
    hours=list(range(a-23*3600,a+1,3600))
    if not all(h in rows for h in hours):return None
    h=np.stack([rows[j] for j in hours]);assert len(h)==24 and hours[-1]==a
    def desc(F):return np.r_[F.mean(0),F[-8:].mean(0)-F[:8].mean(0)]
    return np.r_[h[:,:4].mean(0),desc(h[:,4:6]),desc(h[:,6:8]),desc(h[:,8:10]),desc(h[:,10:12])]
R=[token(a,A) for a in o]
ok=np.array([v is not None for v in R]);X=np.array([v if v is not None else np.zeros(20) for v in R])
for i in np.flatnonzero(ok)[::37]:
    s={j:A[j] for j in range(o[i]-23*3600,o[i]+1,3600)}
    np.testing.assert_equal(token(o[i],s),X[i]);del s[o[i]]
    assert token(o[i],s) is None
F=dict(common=X[:,:4],cycle=X[:,:8],anchored=np.c_[X[:,:4],X[:,8:12]],exact=np.c_[X[:,:4],X[:,12:16]],swapped=np.c_[X[:,:4],X[:,16:20]])
R={}
for yr in (2020,2021):
    lo,hi=[int(np.datetime64(str(v),'s').astype(int)) for v in (yr,yr+1)]
    tr=ok&(t<lo-20*D);m=(t>=lo)&(t<hi);ev=ok&m
    yy=y[m];B=(q[m]>p[m])==yy
    _,g=np.unique(t[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    N=np.c_[np.bincount(g,weights=yy),np.bincount(g,weights=~yy)]
    J=np.random.default_rng(20261215).integers(len(N),size=(1200,len(N)));Q=N[J].sum(1)
    P={'TWIN':q.copy()}
    for k,x in F.items():
        v=q.copy();v[ev]=fit(x,q,y,tr,ev);P[k]=v
    W=(P['swapped'][m]>p[m])==yy
    def ci(a,b):
        d=a.astype(int)-b.astype(int)
        R=np.c_[np.bincount(g,weights=d*yy),np.bincount(g,weights=d*~yy)]
        return np.quantile(100*(R[J].sum(1)/Q).mean(1),[.025,.975]).tolist()
    scores={}
    for k,v in P.items():
        w=v[m];h=(w>p[m])==yy
        scores[k]=dict(ba=float((h[yy].mean()+h[~yy].mean())/2),brier=float(np.square(w-yy).mean()),
                       repair=int(sum(h&~B)),harm=int(sum(~h&B)),ci_twin=ci(h,B),ci_swapped=ci(h,W))
    R[str(yr)]=dict(n=int(sum(m)),eligible=int(sum(ev)),train=int(sum(tr)),scores=scores)
print(json.dumps(dict(reference=pin,mutations=len(np.flatnonzero(ok)[::37]),results=R),indent=2))
