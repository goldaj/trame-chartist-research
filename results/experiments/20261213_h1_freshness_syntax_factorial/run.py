from pathlib import Path
from datetime import datetime
import csv,gzip,hashlib,sys,json
from decimal import Decimal
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import minimize

def sha(f,v):assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==v
def motif(z):
    return float(np.sum(z[:-2]*((z[:-2]==z[2:])&(z[1:-1]==0)))/(len(z)-2))

def run(a20,a21,ref):
    sha(a20,"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532")
    sha(a21,"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70")
    sha(ref,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
    with np.load(ref,allow_pickle=False) as z:
        j=(z["t"]>=1577836800)&(z["t"]<1640995200)
        t,y,q,p=(z[k][j] for k in ("t","y","cut","prior"))
    assert len(t)>17000 and np.all(t%3600==0) and np.all(np.diff(t)>0)
    y=y.astype(bool);mon=t>=1609459200
    assert mon.sum()==8760 and (np.diff(t[mon])==3600).all()
    stop=t-3600-300
    need={u for d in (0,7200) for e in stop-d for u in range(int(e)-3540,int(e)+1,60)};A={}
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
                o,c,v=map(Decimal,(row[1],row[4],row[5]))
                assert ts not in A and v>=0
                A[ts]=int(c>o)-int(c<o) if v else 0
    X=np.zeros((2,len(t),6));mask=np.zeros(len(t),bool)
    off=logit(np.clip(q,1e-8,1-1e-8))
    X[:,:,0]=off-logit(np.clip(p,1e-8,1-1e-8))
    for i,e in enumerate(stop):
        W=[tuple(A.get(u) for u in range(int(e)-d-3540,int(e)-d+1,60)) for d in (7200,0)]
        if any(None in a for a in W): continue
        for j,z in enumerate(W):
            a=np.array(z);other=np.r_[a[:-1:2],a[1:-1:2],a[-1]]
            assert len(a)==len(other)==60 and np.array_equal(np.sort(a),np.sort(other)) and other[-1]==a[-1]
            X[j,i,1:]=[a.mean(),abs(a).mean(),a[-1],motif(a),motif(other)]
        mask[i]=True
    tr=mask&~mon
    def fit(j,cols):
        V=X[j][:,cols]; sd=V[tr].std(0);assert (sd>0).all()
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
    p0,s0,p1,s1,shuffle=map(lambda a:fit(*a),((0,[0,1,2,3]),(0,[0,1,2,3,4]),(1,[0,1,2,3]),(1,[0,1,2,3,4]),(1,[0,1,2,3,5])))
    yy=y[mon]; pp=p[mon]; n=len(yy);B=168
    rng=np.random.default_rng(9417)
    ix=((rng.integers(0,n,(999,(n+B-1)//B))[:,:,None]+np.arange(B))%n).reshape(999,-1)[:,:n]
    Y=yy[ix]
    def ok(p):return (p[mon]>pp)==yy
    def dci(a):
        s=a[ix]
        d=50*((s*Y).sum(1)/Y.sum(1)+(s*~Y).sum(1)/(~Y).sum(1))
        return np.quantile(d,[.025,.975]).tolist()
    def report(s,t):
        u=s[mon];a=ok(s);b=ok(t)
        d=a.astype(np.int8)-b.astype(np.int8)
        def c(m):return [int((m&(yy==k)).sum()) for k in (0,1)]
        return dict(ba=50*(a[yy].mean()+a[~yy].mean()),brier=float(((u-yy)**2).mean()),
                    repairs=c(a&~b),harms=c(~a&b),delta_ci_pp=dci(d))
    inter=ok(s1).astype(int)-ok(p1).astype(int)-ok(s0).astype(int)+ok(p0).astype(int)
    print(json.dumps(dict(n=n,common=int((mask&mon).sum()),train=int(tr.sum()),cut=report(q,q),
       old_profile=report(p0,q),old_syntax=report(s0,q),new_profile=report(p1,q),new_syntax=report(s1,q),new_shuffle=report(shuffle,q),
       freshness=report(p1,p0),syntax_new=report(s1,p1),syntax_old=report(s0,p0),
       interaction_pp=50*(inter[yy].mean()+inter[~yy].mean()),interaction_ci_pp=dci(inter),new_vs_shuffle=report(s1,shuffle)),indent=2))
if __name__=="__main__":run(*sys.argv[1:])
