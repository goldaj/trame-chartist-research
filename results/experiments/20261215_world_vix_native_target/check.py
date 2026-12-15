from pathlib import Path
from hashlib import sha256
import csv,sys,json
import numpy as np
from sklearn.linear_model import LogisticRegression
PIN="89240e92f156d99b81dae156c1affd4b7842467dc7db1bfc96378255250f7679"

def slices(r,b):
    s=0;C=[]
    for i,z in enumerate(r,1):
        s+=abs(z)
        if s>=b:C.append(i);s=0
    return C

def token(a):
    assert len(a)==31
    r=np.diff(a);v=r[-10:];B=max(.001,2*np.median(np.abs(r[:-10])))
    cut=slices(v,B)
    f=np.array([r[-1],sum(r[-5:]),sum(v),a[-1]-np.median(a[-20:]),r[-20:].std()])
    k=len(cut);c=cut[-1] if k else 0
    grid=np.rint(np.linspace(0,c,k+1)).astype(int)[1:] if k else []
    assert len(grid)==len(cut) and (not k or grid[-1]==c and np.all(np.diff(grid)>0))
    def parse(L):
        p=np.r_[0,np.cumsum(v)]
        A=np.diff(p[np.r_[0,np.array(L,dtype=int)]])
        return [A[-1] if k else 0,sum(v[:c]),sum(v[c:]),
                np.sign(A[-1]*A[-2]) if k>=2 else 0,k/10,(10-c)/10]
    return np.r_[f,parse(cut),parse(grid)]

def main():
    q=Path(sys.argv[1]);assert sha256(q.read_bytes()).hexdigest()==PIN
    with q.open() as f:
        D=list(csv.DictReader(f));assert all(d['date']<'2022-01-01' for d in D)
    t=np.array([d['date'] for d in D],dtype='datetime64[D]');P=np.array([float(d['close']) for d in D])
    assert np.all(t[1:]>t[:-1]) and (P>0).all() and (np.diff(t).astype(int)<=4).all()
    assert slices([.02,-.02,.04,.05,-.015],.047)==[3,4]
    a=np.log(P);a_orig=a;t0=np.arange(30,len(t)-1);tt=t[t0+1];X=np.stack([token(a[i-30:i+1]) for i in t0])
    Y=a[t0+1]>a[t0]
    for j in range(0,len(tt),73):
        i=t0[j];a0=a[:i+1].copy()
        np.testing.assert_equal(token(a0[-31:]),X[j])
        b=a.copy();b[i+1:]+=5
        np.testing.assert_equal(token(b[i-30:i+1]),X[j])
    base=X[:,:5];F={'base':base,'adaptive':X[:,:11],'grid':np.c_[base,X[:,11:]]}
    R={}
    for yr in (2020,2021):
        lo,hi=np.datetime64(str(yr)),np.datetime64(str(yr+1))
        m=(tt>=lo)&(tt<hi);T=np.arange(len(tt))<np.flatnonzero(m)[0]-20
        assert t[t0[T].max()+1]<t[t0[m].min()]
        y=Y[m]
        P={'up':np.ones(sum(m)), 'reversal':(base[m,0]<0).astype(float)}
        for name,f in F.items():
            a=f[T];u=(f-a.mean(0))/np.maximum(a.std(0),1e-9)
            P[name]=LogisticRegression(C=.3,solver='lbfgs',max_iter=1000).fit(u[T],Y[T]).predict_proba(u[m])[:,1]
        Q={k:(p>.5)==y for k,p in P.items()}
        _,g=np.unique(tt[m].astype('datetime64[M]'),return_inverse=True)
        N=np.c_[np.bincount(g,weights=y),np.bincount(g,weights=~y)]
        J=np.random.default_rng(20261215).integers(len(N),size=(1200,len(N)));Nj=N[J].sum(1)
        def ci(a,b):
            d=a.astype(int)-b.astype(int)
            S=np.c_[np.bincount(g,weights=d*y),np.bincount(g,weights=d*~y)]
            return np.quantile(100*(S[J].sum(1)/Nj).mean(1),[.025,.975]).tolist()
        s={}
        for k,p in P.items():
            h=Q[k];b=Q['base']
            s[k]=dict(ba=float((h[y].mean()+h[~y].mean())/2),brier=float(np.square(p-y).mean()),
                repairs=int(sum(h&~b)),harms=int(sum(~h&b)),ci_base=ci(h,b),ci_grid=ci(h,Q['grid']))
        R[str(yr)]=dict(n=int(sum(m)),train=int(sum(T)),ups=int(sum(y)),observation_equal=int(sum(a_orig[t0[m]+1]==a_orig[t0[m]])),
                       changed=int(np.sum(np.any(X[m,5:11]!=X[m,11:17],axis=1))),scores=s)
    print(json.dumps(dict(pin=PIN,observations=len(t),results=R),indent=2))
if __name__=="__main__":main()
