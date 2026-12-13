from pathlib import Path
import hashlib,json,sys,numpy as np
from scipy.special import logit,expit
from scipy.optimize import minimize

def make(t,b,y):
    # At origin t[i]-86400, require a further day before using label t[j].
    D=86400
    X=np.full((len(t),3),np.nan); gr=[]; br=[[],[]]
    for i in range(len(t)):
        j=i-2
        if j<0:continue
        assert t[j]==t[i]-2*D
        u=int(b[j]);gr.append(u);br[u].append(int(b[j]!=y[j]))
        if min(map(len,br))<32:continue
        lo,hi=[(sum(a[-32:])+2)/36 for a in br]
        X[i]=np.mean(gr[-32:]),(lo+hi)/2,hi-lo
    return X
def run(ref):
    f=Path(ref)
    assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(f,allow_pickle=False) as z:t,y,q,p=(z[k] for k in ("t","y","additive","prior"))
    assert len(t)==1826 and (np.diff(t)==86400).all() and (t%86400==0).all() and t.max()<1640995200
    y=y.astype(bool);b=q>p;off=logit(np.clip(q,1e-8,1-1e-8))
    R=make(t,b,y);lag=np.roll(R[:,2],32);lag[:32]=np.nan
    i=900
    B=b.copy();Y=y.copy(); B[i-1:]=~B[i-1:];Y[i-1:]=~Y[i-1:]
    assert np.array_equal(make(t,B,Y)[:i+1],R[:i+1],equal_nan=True)
    mask=np.isfinite(R[:,2])&np.isfinite(lag)
    profile=np.column_stack([off-logit(np.clip(p,1e-8,1-1e-8)),R[:,:2]])
    ex=2*b.astype(float)-1
    mon=t>=1609459200;tr=mask&~mon;assert mon.sum()==365 and (mon&mask).sum()==365
    def fit(V,alternative):
        mu=V[tr].mean(0);sd=V[tr].std(0);assert (sd>0).all()
        def norm(X):return np.column_stack([np.ones(len(t)),np.where(mask[:,None],(X-mu)/sd,0)])
        raw=V;V=norm(V)
        U=V[tr];Y=y[tr];O=off[tr]
        def obj(beta):
            z=O+U@beta
            loss=np.mean(np.logaddexp(0,z)-Y*z)+.01*float(beta[1:]@beta[1:])
            g=U.T@(expit(z)-Y)/len(Y);g[1:]+=.02*beta[1:]
            return loss,g
        r=minimize(obj,np.zeros(V.shape[1]),jac=True,method="BFGS",options={"gtol":1e-8})
        assert r.success or np.max(abs(r.jac))<1e-7
        zero=raw.copy();zero[:,-2:]=mu[-2:]
        def predict(N):return np.where(mask,expit(off+N@r.x),q)
        return predict(V),predict(norm(alternative)),predict(norm(zero))
    recent=np.column_stack([profile,R[:,2],R[:,2]*ex])
    delayed=np.column_stack([profile,lag,lag*ex])
    aa,ab,a0=fit(recent,delayed);bb,ba,b0=fit(delayed,recent)
    Y=y[mon];P=p[mon]; n=len(Y);B=28
    rng=np.random.default_rng(9417)
    ix=((rng.integers(0,n,(999,(n+B-1)//B))[:,:,None]+np.arange(B))%n).reshape(999,-1)[:,:n]
    yy=Y[ix]
    def report(u,v):
        u,v=u[mon],v[mon];a=(u>P)==Y;b=(v>P)==Y
        d=(a.astype(np.int8)-b.astype(np.int8))[ix]
        delta=50*((d*yy).sum(1)/yy.sum(1)+(d*~yy).sum(1)/(~yy).sum(1))
        def c(m):return [int((m&(Y==k)).sum()) for k in (0,1)]
        return dict(ba=50*(a[Y].mean()+a[~Y].mean()),brier=float(((u-Y)**2).mean()),
                    repairs=c(a&~b),harms=c(~a&b),delta_ci_pp=np.quantile(delta,[.025,.975]).tolist())
    x=report(aa,q); z=report(bb,q)
    assert abs(x["ba"]-53.53151475094634)<1e-10
    assert abs(z["ba"]-53.74481764105029)<1e-10
    print(json.dumps(dict(n=n,train=int(tr.sum()),ref=report(q,q),
       trained_recent=dict(recent=x, delayed=report(ab,q), centered=report(a0,q),
                           recent_vs_delayed=report(aa,ab), recent_vs_centered=report(aa,a0)),
       trained_delayed=dict(delayed=z,recent=report(ba,q),centered=report(b0,q),
                            recent_vs_delayed=report(ba,bb),delayed_vs_centered=report(bb,b0))),indent=2))
if __name__=="__main__":run(*sys.argv[1:])
