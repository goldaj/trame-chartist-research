from pathlib import Path
import hashlib,sys,json
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import minimize

def sha(f,v):assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==v
def run(h,ref):
    sha(h,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
    sha(ref,"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383")
    with np.load(h,allow_pickle=False) as z:
        th,qh,ph=(z[k] for k in ("t","cut","prior"))
    with np.load(ref,allow_pickle=False) as z:
        t,y,q,p=(z[k] for k in ("t","y","additive","prior"))
    assert len(t)==1826 and len(th)==43800 and np.all(th%3600==0) and np.all(t%86400==0)
    assert t.max()<1640995200 and th.max()<1640995200 and (np.diff(t)==86400).all() and (np.diff(th)>0).all()
    y=y.astype(bool); off=logit(np.clip(q,1e-8,1-1e-8))
    by=dict(zip(th,logit(np.clip(qh,1e-8,1-1e-8))-logit(np.clip(ph,1e-8,1-1e-8))))
    X=np.zeros((len(t),6));mask=np.zeros(len(t),bool)
    X[:,0]=off-logit(np.clip(p,1e-8,1-1e-8))
    def diff(a):return float(a[12:].mean()-a[:12].mean())
    def profile(origin,source):
        times=np.arange(origin-24*3600,origin,3600)
        assert len(times)==24 and times[-1]==origin-3600
        a=np.array([source.get(u,np.nan) for u in times])
        if not np.isfinite(a).all():return None
        return [a.mean(),a.std(),(a>0).mean(),diff(a),diff(np.r_[a[::2],a[1::2]])]
    for i,origin in enumerate(t-86400):
        a=profile(origin,by)
        if a is None:continue
        X[i,1:]=a;mask[i]=True
    i=int(np.flatnonzero(mask)[200]); origin=t[i]-86400
    assert np.array_equal(profile(origin,by),profile(origin,{u:v if u<origin else 1e4 for u,v in by.items()}))
    mon=t>=1577836800;tr=mask&~mon;assert mon.sum()==731
    def fit(cols):
        V=X[:,cols]; sd=V[tr].std(0);assert (sd>0).all()
        V=np.column_stack([np.ones(len(t)),(V-V[tr].mean(0))/sd])
        U=V[tr];Y=y[tr];O=off[tr]
        def obj(beta):
            z=O+U@beta
            loss=np.mean(np.logaddexp(0,z)-Y*z)+.01*float(beta[1:]@beta[1:])
            g=U.T@(expit(z)-Y)/len(Y);g[1:]+=.02*beta[1:]
            return loss,g
        r=minimize(obj,np.zeros(V.shape[1]),jac=True,method="BFGS",options={"gtol":1e-8})
        assert r.success or np.max(abs(r.jac))<1e-7
        return np.where(mask,expit(off+V@r.x),q)
    base=list(range(4)); profile,real,perm=map(fit,(base,base+[4],base+[5]))
    yy=y[mon]; pp=p[mon]; n=len(yy);B=28
    rng=np.random.default_rng(9417)
    ix=((rng.integers(0,n,(999,(n+B-1)//B))[:,:,None]+np.arange(B))%n).reshape(999,-1)[:,:n]
    Y=yy[ix]
    def report(s,t):
        u,v=s[mon],t[mon];a=(u>pp)==yy;b=(v>pp)==yy
        d=(a.astype(np.int8)-b.astype(np.int8))[ix]
        delta=50*((d*Y).sum(1)/Y.sum(1)+(d*~Y).sum(1)/(~Y).sum(1))
        def c(m):return [int((m&(yy==k)).sum()) for k in (0,1)]
        return dict(ba=50*(a[yy].mean()+a[~yy].mean()),brier=float(((u-yy)**2).mean()),
                    repairs=c(a&~b),harms=c(b&~a),delta_ci_pp=np.quantile(delta,[.025,.975]).tolist())
    print(json.dumps(dict(n=n,common=int((mask&mon).sum()),train=int(tr.sum()), 
                          twin=report(q,q),profile=report(profile,q),real=report(real,q),perm=report(perm,q),
                          real_vs_profile=report(real,profile),real_vs_perm=report(real,perm)),indent=2))
if __name__=="__main__":run(*sys.argv[1:])
