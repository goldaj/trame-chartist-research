import sys,json,hashlib
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import minimize
D=86400
def des(x,last):
    a,b,c=np.array(x).reshape(3,2).mean(axis=1)
    return (np.mean(x),last-x[-1],c-a,c-2*b+a,b-2*a+c)
assert des([0,0,1,1,2,2],3)==(1,1,2,0,3)
def build(t,z):
    year=np.array([datetime.fromtimestamp(int(v),timezone.utc).year for v in t]);F=np.zeros((len(z),5))
    for k in range(6,len(z)):
        if year[k]!=year[k-6] or t[k]-t[k-6]!=6*D:continue
        F[k]=des(z[k-6:k],z[k])
    return F,year
x=np.arange(20)*.05
t=1500000000+np.arange(20)*D
v,_=build(t,x);w,_=build(t,np.r_[x[:15],x[15:]+1])
assert np.array_equal(v[:15],w[:15])
def acc(v,y):
    return 50*(v[y].mean(axis=0)+v[~y].mean(axis=0))
def run(f):
    assert hashlib.sha256(Path(f).read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    with np.load(f,allow_pickle=False) as z:t,y,p,q=[z[k] for k in ('t','y','prior','additive')]
    assert np.all(t%D==0) and np.all(np.diff(t)>0) and t.max()<1640995200
    y=y.astype(bool); off=logit(q)-logit(p); X,g=build(t,np.clip(off,-1,1));train=g<=2019
    A=[X[:,:2],X[:,:3],X[:,:4],X[:,[0,1,2,4]]];K=[]
    for x in A:
        V=x[train];U=y[train].astype(int);b=off[train]
        def f(w):
            z=b+V@w
            return np.sum(np.logaddexp(0,z)-U*z)+np.dot(w,w),V.T@(expit(z)-U)+2*w
        fit=minimize(f,np.zeros(V.shape[1]),method='L-BFGS-B',jac=True,options={'ftol':1e-14,'gtol':1e-8,'maxiter':1000})
        assert fit.success
        K.append(fit.x)
    ns=['twin','context','slope','curve','permuted_fit','permuted_fixed']
    scores=np.column_stack([off,*[off+a@k for a,k in zip(A,K)],off+A[-1]@K[2]])
    prob=expit(scores+logit(p)[:,None]); prob[:,0]=q
    correct=(scores>0)==y[:,None]
    correct[:,0]=(q>p)==y
    rng=np.random.default_rng(1213); R={}
    for k in (2020,2021,'all'):
        ix=np.flatnonzero(~train if k=='all' else g==k)
        H=correct[ix];Y=y[ix];Q=prob[ix];n=len(ix)
        draws=[]
        for _ in range(2000):
            w=(rng.integers(0,n,(int(np.ceil(n/7)),1))+np.arange(7)).ravel()[:n]%n
            bs=acc(H[w],Y[w]);draws.append(bs[3]-bs[[0,2,4,5]])
        R[k]=dict(n=n,ba=dict(zip(ns,acc(H,Y))),brier=dict(zip(ns,np.mean((Q-Y[:,None])**2,axis=0))),
             repairs=np.count_nonzero(H&~H[:,[0]],axis=0).tolist(),harms=np.count_nonzero(~H&H[:,[0]],axis=0).tolist(),
             contrast_ci95=np.percentile(draws,[2.5,97.5],axis=0).T.tolist())
    print(json.dumps(dict(n=len(X),n_train=int(train.sum()),coef=[k.tolist() for k in K],results=R),indent=2))
if __name__=='__main__':run(sys.argv[1])
