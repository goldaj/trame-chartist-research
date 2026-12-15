from pathlib import Path
import sys,hashlib,json
import numpy as np
from research.token_grammar.triscope import fit
f=Path(sys.argv[1]);pin="e1d741f51e7b66f0d5cdd997f9eda406bc12a54e10197cf281a6ba1ad37ca3aa"
assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
s=f.read_text();i=s.index('PINS={');s=s[:i]+s[i:].replace('PINS={','PINS={2017:"4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e",2018:"5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822",',1)
n={};exec(compile(s[:s.index('res={}')],str(f),'exec'),n)
t,y,p,q,o,ok,X=n['t'],n['y'],n['p'],n['q'],n['o'],n['ok'],n['X']
lo=int(np.datetime64('2021','s').astype(int));mid=int(np.datetime64('2019','s').astype(int))
te=(o>=lo)&(t<1640995200);ev=ok&te
tr=ok&(t<lo-86400)
u=np.flatnonzero(tr&(t<mid));v=np.flatnonzero(tr&(t>=mid));c=min(len(u),len(v))
T={'old':np.isin(np.arange(len(t)),u[-c:]),'recent':np.isin(np.arange(len(t)),v[-c:]),'long':tr}
assert len(t)==43800 and sum(te)==8759 and sum(T['old'])==sum(T['recent'])==c
F={'common':X[:,:4],'anchored':np.c_[X[:,:4],X[:,6:8]],'hist_anchor':np.c_[X[:,:4],X[:,10:12]]}
P={}
for k,m in T.items():
    for a,z in F.items():
        w=q.copy();w[ev]=fit(z,q,y,m,ev);P[k,a]=w[te]
    P[k,'CUT']=q[te]
Y=y[te];H={k:(v>p[te])==Y for k,v in P.items()};B=(q[te]>p[te])==Y
_,g=np.unique(o[te]//604800,return_inverse=True)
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
    for a in ('CUT',*F):
        h=H[k,a];r[a]=dict(ba=ba(h),brier=float(np.square(P[k,a]-Y).mean()),repair=int(sum(h&~B)),harm=int(sum(~h&B)),
          ci_vs_hist=ci(h,H[k,'hist_anchor']),ci_vs_recent=ci(h,H['recent',a]))
    res[k]=dict(train=int(T[k].sum()),scores=r)
print(json.dumps(dict(n=int(sum(te)),active=int(sum(ev)),result=res),indent=2))
