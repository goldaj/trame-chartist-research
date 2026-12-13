from pathlib import Path
from datetime import datetime
import csv,gzip,hashlib,sys,json
from decimal import Decimal
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import minimize

def sha(f,v):assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==v
def s(x):return int(x>0)-int(x<0)
def geom(w):
    g=sum(a*d-b*c for i,(a,b) in enumerate(w) for c,d in w[i+1:])
    h=sum(abs(a*b) for a,b in w)
    return s(g)*max(0,abs(g)-h)/66, (g+sum(a*b for a,b in w))/66,h/12
assert geom([(1,1)])[0]==0 and geom([(1,0),(0,1)])[0]==1/66

def run(a20,a21,ref):
    sha(a20,"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532")
    sha(a21,"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70")
    sha(ref,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
    with np.load(ref,allow_pickle=False) as z:
        j=(z["t"]>=1577836800)&(z["t"]<1640995200)
        t,y,q,p=(z[k][j] for k in ("t","y","cut","prior"))
    assert np.all(t%3600==0) and np.all(np.diff(t)>0)
    y=y.astype(bool); mon=t>=1609459200
    assert mon.sum()==8760 and (~mon).sum()>=8700 and (np.diff(t[mon])==3600).all()
    need={u for e in t-3900 for u in range(int(e)-660,int(e)+1,60)};A={}
    for file in (a20,a21):
        last=0
        with gzip.open(file,"rt") as f:
            rd=csv.reader(f)
            assert next(rd)[:6]==["datetime_utc","open","high","low","close","volume"]
            for row in rd:
                ts=int(datetime.fromisoformat(row[0]).timestamp())+60
                if ts>=1640995200:break
                assert row[0].endswith("+00:00") and ts%60==0 and ts>last
                last=ts
                if ts not in need:continue
                o,hi,lo,c,v=map(Decimal,row[1:6])
                assert lo<=min(o,c)<=max(o,c)<=hi and v>=0 and ts not in A
                A[ts]=(s(c-o),s((hi-max(o,c))-(min(o,c)-lo))) if v else (0,0)
    mask=np.zeros(len(t),bool);X=np.zeros((len(t),9))
    off=logit(np.clip(q,1e-8,1-1e-8))
    X[:,0]=off-logit(np.clip(p,1e-8,1-1e-8))
    for i,e in enumerate(t-3900):
        W=tuple(A.get(u) for u in range(int(e)-660,int(e)+1,60))
        if None in W:continue
        real,impose,h=geom(W);perm=geom(W[::2]+W[1::2])[0]
        ar=np.array(W)
        X[i,1:]=[*ar.mean(0),*abs(ar).mean(0),h,real,perm,impose];mask[i]=True
    tr=mask&~mon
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
    base=list(range(6)); profile,real,perm,impose=map(fit,(base,base+[6],base+[7],base+[8]))
    yy=y[mon]; pp=p[mon]; n=len(yy);B=168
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
    print(json.dumps(dict(n=n,common=int((mask&mon).sum()),train=int(tr.sum()),robust_nonzero_monitor=int(np.sum(mon&mask&(X[:,6]!=0))),
                          cut=report(q,q),profile=report(profile,q),real=report(real,q),perm=report(perm,q),imposed=report(impose,q),
                          real_vs_profile=report(real,profile),real_vs_perm=report(real,perm)),indent=2))
if __name__=="__main__":run(*sys.argv[1:])
