import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.s3r_d1.compass_d1 import daily,cohort,DAY,END
from research.s3r_d1.twin import encode
from research.s3r_exotic.orbit import ridge
from research.token_grammar.wickchoir import read
H=3600
from scipy.optimize import minimize,brentq
from scipy.special import expit,logit
TH=np.array([-.03,-.01,0,.01,.03])
def fit(x,y):
    n,k=y.shape; d=x.shape[1];m=x.mean(axis=0);s=np.maximum(.01,x.std(axis=0));X=(x-m)/s
    def objective(b):
        z=X@b[k:,None]+b[None,:k];err=expit(z)-y
        loss=(np.logaddexp(0,z)-y*z).mean()+.05*np.dot(b[k:],b[k:])
        g=np.r_[err.mean(axis=0)/k,X.T@err.mean(axis=1)/n+.1*b[k:]]
        return loss,g
    ini=np.r_[logit(y.mean(axis=0)),np.zeros(d)]
    r=minimize(objective,ini,jac=True,method="L-BFGS-B",options=dict(maxiter=500,ftol=1e-14,gtol=1e-8))
    assert r.success and np.max(np.abs(objective(r.x)[1]))<1e-6
    return m,s,r.x[:k],r.x[k:]
def pred(x,z):
    m,s,a,b=z
    return expit(((x-m)/s)@b[:,None]+a[None,:])
def fixture():
    x=np.arange(101)[:,None]*.02
    r=(x[:,0]-1)*.1
    T=r[:,None]>TH
    p=pred(x,fit(x,T))
    assert np.all(np.diff(p,axis=1)<0) and np.all(np.diff(p[:,2])>0)
def main():
    fixture()
    end,a=read("H1",Path("input"),H)
    k=np.searchsorted(end,END);end,a=end[:k],a[:k]
    pin=sha256(end.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()
    assert pin=="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
    t,p=daily(end-H,a[:,3]);tv,v=daily(end-H,a[:,4]);np.testing.assert_array_equal(t,tv)
    i=cohort(t);target=t[i+1];y=p[i+1,-1]>p[i,-1]
    assert target.max()<END
    plain=encode(t,p,i,v)["additive"]
    Y=np.log(p[i+1,-1]/p[i,-1])[:,None]>TH
    np.testing.assert_array_equal(Y[:,2],y)
    ix=[]; P=[[] for _ in range(6)]; prior=[]; cs=[]
    days=target.astype("datetime64[s]").astype("datetime64[Y]")
    for yr in range(2017,2022):
        s=int(np.datetime64(str(yr),"s").astype(int));e=int(np.datetime64(str(yr+1),"s").astype(int))
        tr=target<s-20*DAY;te=(target>=s)&(target<e)
        b=ridge(plain[tr],plain[te],y[tr])
        ix.extend(np.flatnonzero(te));prior.extend([y[tr].mean()]*te.sum());P[0].extend(b)
        X,U=plain[tr],plain[te];a=Y[tr]
        rand=np.random.default_rng(20261213+yr)
        fake=a.copy(); aux=[0,1,3,4]; train_days=days[tr]
        for date in np.unique(train_days):
            z=np.flatnonzero(train_days==date)
            fake[np.ix_(z,aux)]=a[np.ix_(rand.permutation(z),aux)]
        np.testing.assert_array_equal(fake[:,2],a[:,2])
        cen=fit(X,a[:,[2]])
        m,s,inter,beta=cen
        W=(X-m)/s;f=W@beta
        rec=[]
        G=[]
        for j in range(5):
            c=brentq(lambda z:float(expit(f+z).mean()-a[:,j].mean()),-100,100)
            if j==2:assert abs(c-inter[0])<1e-6
            G.append(W.T@(expit(f+c)-a[:,j])/len(W))
        assert np.max(np.abs(G[2]+.1*beta))<1e-6
        for g in G:
            rec.append(float(np.dot(g,G[2])/np.linalg.norm(g)/np.linalg.norm(G[2])))
        cs.append(rec)
        for yy,j,k in [(a[:,[2]],1,0),(a,2,2),(fake,3,2),(a[:,[1,2,3]],4,1),(a[:,[0,2,4]],5,1)]:
            p0=pred(U,fit(X,yy))
            if j==2:assert np.all(np.diff(p0,axis=1)<0)
            P[j].extend(p0[:,k])
    f=Path("daily39/private_predictions.npz")
    assert sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(f,allow_pickle=False) as g:
        for name,val in [("t",target[ix]),("y",y[ix]),("prior",prior)]:np.testing.assert_array_equal(g[name],val)
        np.testing.assert_allclose(g["additive"],P[0],rtol=0,atol=1e-12)
        np.testing.assert_array_equal(g["additive"]>g["prior"],np.asarray(P[0])>prior)
    t,y=target[ix],y[ix];prior=np.array(prior);P=np.array(P);hits=(P>prior)==y
    assert len(y)==1826
    rng=np.random.default_rng(20261213)
    Y=t.astype("datetime64[s]").astype("datetime64[Y]")
    M=t.astype("datetime64[s]").astype("datetime64[M]")
    blocks=[[np.flatnonzero(M==m) for m in np.unique(M[Y==j])] for j in np.unique(Y)]
    def ba(i,u):return float((np.mean(u[i][y[i]])+np.mean(u[i][~y[i]]))/2)
    draws=[np.concatenate([v[k] for v in blocks for k in rng.integers(len(v),size=len(v))]) for _ in range(1000)]
    R=[]
    for j,hit in enumerate(hits):
        boot=[ba(i,hit)-ba(i,hits[0]) for i in draws]
        R.append(dict(ba=ba(np.arange(len(y)),hit),brier=float(np.mean((P[j]-y)**2)),
                 repairs=int(sum(hit&~hits[0])),harms=int(sum(~hit&hits[0])),ci=np.quantile(boot,[.025,.975]).tolist()))
    direct=[ba(i,hits[2])-ba(i,hits[1]) for i in draws]
    print(json.dumps(dict(n=len(y),results=R,ord_vs_central=np.quantile(direct,[.025,.975]).tolist(),cosine_means=np.mean(cs,axis=0).tolist(),negative_counts=np.sum(np.array(cs)<0,axis=0).tolist())))
if __name__=="__main__":main()
