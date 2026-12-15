from pathlib import Path
import contextlib,hashlib,io,json,sys,runpy
import numpy as np
p=Path(sys.argv[1]);pin="8c9848648313fab329f8424d6c7db57c8968d5d8753a2e2b95a65d2c59fa7a51"
assert hashlib.sha256(p.read_bytes()).hexdigest()==pin
old=sys.argv
try:
    sys.argv=[str(p),*old[2:]]
    with contextlib.redirect_stdout(io.StringIO()):s=runpy.run_path(str(p))
finally:sys.argv=old
t,y,p,q,X,Y,ok=[s[k] for k in ('t','y','p','q','X','Y','ok')]
P={k:v.copy() for k,v in s['P'].items() if k!='delay'}
def fit(F,tr,ev,fair):
    T=F[tr];mu=T.mean(0);sd=T.std(0)
    scale=np.maximum(1,sd)
    if fair:scale[2:]=np.where(sd[2:]>=1e-8,sd[2:],1.)
    u=(T-mu)/scale;v=(F[ev]-mu)/scale
    w=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y[tr]-q[tr])/len(u))
    return np.clip(q[ev]+.5*(v@w),0,1)
feat={'rank_only':(X[:,[0,1,4]],False),'level_delta_fair':(X[:,:4],True),'all_fair':(X[:,:5],True)}
for k in feat:P[k]=q.copy()
for yr in range(2017,2022):
    tr=ok&(t<int(np.datetime64(str(yr),'s').astype(int))-20*86400);ev=ok&(Y==yr)
    if sum(tr)<90 or not np.any(ev):continue
    np.testing.assert_allclose(fit(X[:,:5],tr,ev,False),P['premium'][ev],rtol=0,atol=1e-14)
    for k,(F,fair) in feat.items():P[k][ev]=fit(F,tr,ev,fair)
H={k:(v>p)==y for k,v in P.items()}
disagree = int(sum(H["premium"] != H["rank_only"]))
mo=t.astype('datetime64[s]').astype('datetime64[M]')
_,g=np.unique(mo,return_inverse=True)
N=np.c_[np.bincount(g,weights=y),np.bincount(g,weights=~y)]
J=np.random.default_rng(20261215).integers(len(N),size=(1200,len(N)));Q=N[J].sum(1)
def ci(h,k):
    d=h.astype(int)-k.astype(int)
    R=np.c_[np.bincount(g,weights=d*y),np.bincount(g,weights=d*~y)]
    return np.quantile(100*(R[J].sum(1)/Q).mean(1),[.025,.975]).tolist()
def ba(h,z):return float((h[z].mean()+h[~z].mean())/2)
B=H['TWIN'];Z={}
for k,h in H.items():
    Z[k]=dict(ba=ba(h,y),brier=float(np.square(P[k]-y).mean()),repair=int(sum(h&~B)),harm=int(sum(~h&B)),
       ci_vs_twin=ci(h,B),ci_vs_rank=ci(h,H['rank_only']),
       by_year={str(j):ba(h[Y==j],y[Y==j]) for j in range(2017,2022)})
print(json.dumps(dict(source_pin=pin,disagree_rank_full=disagree,n=len(t),active=int(sum(ok)),scores=Z),indent=2))
