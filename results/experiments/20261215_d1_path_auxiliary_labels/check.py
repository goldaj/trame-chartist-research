from pathlib import Path
import hashlib,json
import numpy as np
from sklearn.linear_model import LogisticRegression
from scipy.special import expit,logit
from research.token_grammar.wickchoir import read
from research.token_grammar import triscope as tr
PINS=('bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3',
      '2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383')
H=3600;D=24*H
def locate(s,v):
    j=np.minimum(np.searchsorted(s,v),len(s)-1)
    return j,s[j]==v
def features(s,x,o):
    h=o[:,None]+H*np.arange(-23,1)
    j,ok=locate(s,h);A=x[j];r=np.log(A[:,:,3]/A[:,:,0])
    f=np.c_[np.log(A[:,-1,3]/A[:,0,0]),np.log(A[:,:,1].max(1)/A[:,:,2].min(1)),r.std(1),
        np.abs(r).sum(1),np.log1p(A[:,:,4].reshape(-1,4,6).sum(2)),r.reshape(-1,4,6).sum(2)]
    return f,ok.all(1)
def model(F0,labels,F1,group):
    L=LogisticRegression(C=.3,solver='lbfgs',max_iter=1000).fit(F0,labels)
    W=L.predict_proba(F1)
    return W[:,(L.classes_%2==1) if group else (L.classes_==1)].sum(1)
def main():
    f=Path("daily39/private_predictions.npz");assert hashlib.sha256(f.read_bytes()).hexdigest()==PINS[1]
    with np.load(f) as z:t,y,p,q=[z[k] for k in ('t','y','prior','additive')]
    assert len(t)==1826 and np.all(t%D==0) and max(t)<tr.END
    s,x=read('H1',Path('input'),H);n=np.searchsorted(s,tr.END);s=s[:n];x=x[:n]
    assert hashlib.sha256(s.astype('<i8').tobytes()+x.astype('<f8').tobytes()).hexdigest()==PINS[0]
    o=t-D;X,ok=features(s,x,o)
    for k in np.flatnonzero(ok)[::39]:
        e=np.searchsorted(s,o[k],side='right')
        a,m=features(s[:e],x[:e],o[k:k+1]);assert m[0]
        np.testing.assert_equal(a[0],X[k])
    e0,g0=locate(s,o);e1,g1=locate(s,o+12*H);e2,g2=locate(s,t)
    good=g0&g1&g2;v=x[:,3]
    assert np.array_equal(v[e2[good]]>v[e0[good]],y[good])
    a=(v[e1]>v[e0]).astype(int);b=(v[e2]>v[e1]).astype(int)
    cal=t.astype('datetime64[s]').astype('datetime64[M]')
    out={}
    for yr in (2020,2021):
        lo,hi=[int(np.datetime64(str(v),'s').astype(int)) for v in (yr,yr+1)]
        train=ok&good&(t<lo-20*D);te=(t>=lo)&(t<hi);E=te&ok
        A=X[train];U=(X-A.mean(0))/np.maximum(A.std(0),1e-9)
        z=y[train].astype(int);m=cal[train];P={'TWIN':q.copy()}
        rng=np.random.default_rng(20261215);x0=a[train].copy()
        for mo in np.unique(m):
            for side in (0,1):
                i=np.flatnonzero((m==mo)&(z==side))
                x0[i]=rng.permutation(x0[i])
                assert sum(x0[i])==sum(a[train][i])
        data={'binary':z,'early':z+2*a[train],'late':z+2*b[train],'permuted':z+2*x0}
        def log(x):return logit(np.clip(x,1e-6,1-1e-6))
        for k,r in data.items():
            W=model(U[train],r,U[E],k!='binary')
            if k=='early':
                y0=y.copy();y0[te]=~y0[te]
                np.testing.assert_equal(W,model(U[train],y0[train].astype(int)+2*a[train],U[E],True))
            w=q.copy();w[E]=expit(log(q[E])+.25*(log(W)-log(z.mean())));P[k]=w
        z=y[te];S={k:(v[te]>p[te])==z for k,v in P.items()};B=S['TWIN']
        _,g=np.unique(cal[te],return_inverse=True)
        N=np.c_[np.bincount(g,weights=z),np.bincount(g,weights=~z)]
        J=np.random.default_rng(20261215).integers(len(N),size=(1200,len(N)));Nj=N[J].sum(1)
        def ci(a,b):
            d=a.astype(int)-b.astype(int)
            I=np.c_[np.bincount(g,weights=d*z),np.bincount(g,weights=d*~z)]
            return np.quantile(100*(I[J].sum(1)/Nj).mean(1),[.025,.975]).tolist()
        M={}
        for k,v in P.items():
            h=S[k];M[k]=dict(ba=float((h[z].mean()+h[~z].mean())/2),brier=float(np.square(v[te]-z).mean()),
                swap_binary=int(sum(h!=S['binary'])),repair=int(sum(h&~B)),harm=int(sum(~h&B)),
                ci_twin=ci(h,B),ci_binary=ci(h,S['binary']),ci_permuted=ci(h,S['permuted']))
        out[str(yr)]=dict(n=int(te.sum()),train=int(train.sum()),active=int(E.sum()),
            train_contingency={k:np.bincount(v).tolist() for k,v in data.items()},scores=M)
    print(json.dumps(dict(pins=PINS,results=out),indent=2))
if __name__=="__main__":main()
