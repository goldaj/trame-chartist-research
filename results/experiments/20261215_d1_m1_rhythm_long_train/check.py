from pathlib import Path
import hashlib,sys,json
import numpy as np
from research.token_grammar.triscope import fit
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="e1d741f51e7b66f0d5cdd997f9eda406bc12a54e10197cf281a6ba1ad37ca3aa"
s=src.read_text();scope={}
s=s.replace("PINS={",'PINS={2017:"4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e",2018:"5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822",',1)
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
cut=int(np.datetime64('2021','s').astype(int));mid=int(np.datetime64('2019','s').astype(int))
te=(t>=cut)&(t<1640995200);ev=ok&te
tr=ok&(t<cut-20*D)
a=np.flatnonzero(tr&(t<mid));b=np.flatnonzero(tr&(t>=mid));c=min(len(a),len(b))
T={'old':np.isin(np.arange(len(t)),a[-c:]),'recent':np.isin(np.arange(len(t)),b[-c:]),'long':tr}
assert sum(te)==365 and sum(T['old'])==sum(T['recent'])==c
F={'common':X[:,:4],'anchored':np.c_[X[:,:4],X[:,8:12]],'hist_anchor':np.c_[X[:,:4],X[:,16:20]]}
P={}
for k,m in T.items():
    for a,z in F.items():
        w=q.copy();w[ev]=fit(z,q,y,m,ev);P[k,a]=w[te]
    P[k,'TWIN']=q[te]
Y=y[te];H={k:(v>p[te])==Y for k,v in P.items()};B=(q[te]>p[te])==Y
_,g=np.unique(t[te].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
N=np.c_[np.bincount(g,weights=Y),np.bincount(g,weights=~Y)]
J=np.random.default_rng(20261215).integers(len(N),size=(1200,len(N)));Q=N[J].sum(1)
def ci(a,b):
    v=a.astype(int)-b.astype(int)
    R=np.c_[np.bincount(g,weights=v*Y),np.bincount(g,weights=v*~Y)]
    return np.quantile(100*(R[J].sum(1)/Q).mean(1),[.025,.975]).tolist()
def ba(h):return float((h[Y].mean()+h[~Y].mean())/2)
res={}
for k in T:
    r={}
    for a in ('TWIN',*F):
        h=H[k,a];r[a]=dict(ba=ba(h),brier=float(np.square(P[k,a]-Y).mean()),repair=int(sum(h&~B)),harm=int(sum(~h&B)),
          ci_vs_hist=ci(h,H[k,'hist_anchor']),ci_vs_recent=ci(h,H['recent',a]))
    res[k]=dict(train=int(T[k].sum()),scores=r)
print(json.dumps(dict(n=int(sum(te)),active=int(sum(ev)),result=res),indent=2))
