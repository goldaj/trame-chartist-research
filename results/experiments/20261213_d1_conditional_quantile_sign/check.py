from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from scipy.optimize import minimize,check_grad
from research.s3r_d1.compass_d1 import daily,cohort,DAY,END
from research.s3r_d1.twin import encode
from research.s3r_exotic.orbit import ridge
from research.token_grammar.wickchoir import read
H=3600
SEM="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
REF="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"

def loss(beta,X,y,tau):
    r=y-X@beta
    smooth=np.hypot(r,.02)
    value=np.mean(.5*smooth+(tau-.5)*r)+.05*sum(beta[1:]**2)
    diff=-(X.T@(.5*r/smooth+tau-.5))/len(X)
    diff[1:]+=.1*beta[1:]
    return value,diff

def quant(a,b,y,tau):
    norm=np.maximum(1,a.std(0));avg=a.mean(0)
    X=np.c_[np.ones(len(a)),(a-avg)/norm]
    Z=np.c_[np.ones(len(b)),(b-avg)/norm]
    fit=minimize(loss,np.zeros(X.shape[1]),args=(X,y,tau),jac=True,
                 method="L-BFGS-B",options=dict(maxiter=500,gtol=1e-8,ftol=1e-14))
    g=np.max(abs(fit.jac))
    assert fit.success and g<1e-6,(fit.message,g)
    return Z@fit.x,float(g),int(fit.nit)

def ba(y,hit,idx):
    a=hit[idx];b=y[idx]
    return float((a[b].mean()+a[~b].mean())/2)

def main():
    X=np.c_[np.ones(6),np.arange(6)/3];g=np.arange(6)/7
    assert check_grad(lambda z:loss(z,X,g,.43)[0],lambda z:loss(z,X,g,.43)[1],np.array([.2,.3]))<2e-6
    m=np.array([-10,-1,1,2,2,2]);assert m.mean()!=np.quantile(m,.25)<0<np.median(m)
    e,h=read("H1",Path("input"),H);k=np.searchsorted(e,END);e,h=e[:k],h[:k]
    assert sha256(e.astype("<i8").tobytes()+h.astype("<f8").tobytes()).hexdigest()==SEM
    t,p=daily(e-H,h[:,3]);q,v=daily(e-H,h[:,4]);np.testing.assert_array_equal(t,q)
    g=cohort(t);target=t[g+1];ret=np.log(p[g+1,-1]/p[g,-1]);y=ret>0
    F=encode(t,p,g,v)["additive"];assert F.shape[1]==14
    f=Path("daily39/private_predictions.npz");assert sha256(f.read_bytes()).hexdigest()==REF
    C=np.load(f);P=[];Y=[];T=[];R=[];hit=[];fold=[]
    for yr in range(2017,2022):
        s=int(np.datetime64(str(yr),"s").astype(int));z=int(np.datetime64(str(yr+1),"s").astype(int))
        tr=target<s-20*DAY;te=(target>=s)&(target<z)
        a,b,u=F[tr],F[te],y[tr];v=ret[tr];pi=float(u.mean())
        w=float(np.median(abs(v)));assert w>0
        yq=v/w
        ids=np.flatnonzero(v!=0)
        rolled=v.copy();rolled[ids]=np.sign(v[ids])*np.roll(abs(v[ids]),31);rolled/=w
        assert np.array_equal(rolled>0,u)
        A=ridge(a,b,u)
        B,bg,bi=quant(a,b,yq,.5)
        D,dg,di=quant(a,b,yq,1-pi)
        E,eg,ei=quant(a,b,rolled,1-pi)
        k=y[te];row=np.c_[A>pi,B>0,D>0,E>0]==k[:,None]
        fold.append(dict(year=yr,tau_balanced=1-pi,max_gradient=max(bg,dg,eg),max_iterations=max(bi,di,ei),
            ba=[ba(k,x,np.arange(len(k))) for x in row.T]))
        P.extend(A);T.extend(target[te]);Y.extend(k);R.extend([pi]*int(te.sum()));hit.extend(row)
    P,Y,T,R,hit=map(np.asarray,(P,Y,T,R,hit));N=len(Y)
    for k,W in [("t",T),("y",Y),("prior",R)]:np.testing.assert_array_equal(C[k],W)
    np.testing.assert_allclose(C["additive"],P,rtol=0,atol=1e-12)
    np.testing.assert_array_equal(C["additive"]>R,P>R)
    mo=T.astype("datetime64[s]").astype("datetime64[M]");groups=[np.flatnonzero(mo==z) for z in np.unique(mo)]
    rng=np.random.default_rng(20261213)
    draws=[np.concatenate([groups[x] for x in r]) for r in rng.integers(len(groups),size=(1000,len(groups)))]
    scores=[]
    for i,W in enumerate(hit.T):
        ci=np.quantile([ba(Y,W,d)-ba(Y,hit[:,0],d) for d in draws],[.025,.975])
        scores.append(dict(ba=ba(Y,W,np.arange(N)),ci=ci.tolist(),
          repairs=int((W&~hit[:,0]).sum()),harms=int((~W&hit[:,0]).sum()),
          class_recall=[float(W[Y].mean()),float(W[~Y].mean())]))
    contrasts={}
    for i,j in [(2,1),(2,3)]:contrasts[f"{i}-{j}"]=np.quantile([ba(Y,hit[:,i],d)-ba(Y,hit[:,j],d) for d in draws],[.025,.975]).tolist()
    print(json.dumps(dict(n=N,scores=scores,folds=fold,contrasts=contrasts,source_sha=SEM,ref_sha=REF)))
if __name__=="__main__":main()
