from hashlib import sha256
from pathlib import Path
import json
import numpy as np
from scipy.special import expit,logit
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from research.token_grammar.wickchoir import read
H=3600
D=86400
END=1640995200
START=1483228800
def vocab(w,k):
    return {w[j:j+n] for n in range(1,k+1) for j in range(len(w)-n+1)}
def stream(ref,w,k):
    T=vocab(ref,k) if k else set()
    ext={z[:-1] for z in T if len(z)>1}
    i=0;last=();emitted=0;A=[]
    for h in range(1,len(w)+1):
        while i<h:
            z=w[i:h]
            if k:
                if h<24 and z in ext:break
                n=next((n for n in range(min(k,len(z)),0,-1) if z[:n] in T),1)
            else:
                if len(z)<3 and h<24:break
                n=min(3,len(z))
            last=z[:n];emitted=h;i+=n
        A.append((len(last)/6,sum(last)/len(last) if last else 0,(h-emitted)/24 if last else 1,(h-i)/6))
    return np.asarray(A)
def source(t,p):
    A=np.full((3,len(t),4),np.nan)
    cuts=np.r_[0,np.flatnonzero(np.diff((t-1)//D))+1,len(t)]
    prev=None;dprev=-2
    for i,j in zip(cuts[:-1],cuts[1:]):
        d=(t[i]-1)//D
        delta=t[i:j]-d*D
        n=next((k for k,h in enumerate(delta,1) if h!=k*H),len(delta)+1)-1
        if n>0 and i>0 and t[i-1]==d*D:
            w=tuple(np.sign(np.diff(p[i-1:i+n])).astype("i8"))
            if dprev+1==d and prev is not None:
                for k,lim in enumerate((6,2,0)):A[k,i:i+n]=stream(prev,w,lim)
            prev=w if n==24 else None
        else:prev=None
        dprev=d
    return A
def find(o,t,A):
    want=o-H
    ix=np.searchsorted(t,want)
    ok=(ix<len(t));j=np.minimum(ix,len(t)-1)
    ok=ok&(t[j]==want)&np.isfinite(A[0,j,0])
    assert np.all(t[j[ok]]+H<=o[ok])
    return np.flatnonzero(ok),A[:,j[ok],:]
def check():
    ref=(0,)*7+(1,)*17
    x=(0,0,1)*8;y=x[:5]+(1,)*19
    for k in (6,2,0):
        m=stream(ref,x,k);np.testing.assert_array_equal(m[:5],stream(ref,y,k)[:5])
        np.testing.assert_array_equal(m[:5],stream(ref,x[:5],k))
        assert m[-1,-1]==0
def main():
    check()
    z,a=read("H1",Path("input"),H)
    m=z<END;z,a=z[m],a[m]
    assert sha256(z.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()=="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
    p=Path("exotic54/private_predictions.npz")
    assert sha256(p.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(p,allow_pickle=False) as f:t,y,pri,q=[f[w] for w in ("t","y","prior","cut")]
    idx=np.searchsorted(z,t);assert np.array_equal(z[idx],t) and np.array_equal(z[idx-1]+H,t) and np.array_equal(a[idx,3]>a[idx-1,3],y)
    tr=(z[1:]<START-24*H)&(z[1:]-z[:-1]==H); yy=a[1:,3]>a[:-1,3]
    o=t-H
    S=source(z,a[:,3]);j,X=find(z[:-1][tr],z,S);k,V=find(o,z,S)
    future=z>=o[100];a2=a[:,3].copy();a2[future]*=10
    R=source(z,a2)
    np.testing.assert_array_equal(R[:,~future],S[:,~future])
    Q=[q]
    for x,v in zip(X,V):
        sc=StandardScaler().fit(x)
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(x),yy[tr][j])
        h=lr.decision_function(sc.transform(v))-lr.intercept_[0]
        p=q.copy();p[k]=expit(logit(q[k])+np.clip(h,-1,1)*.25)
        Q.append(p)
    _,g=np.unique((o//D+3)//7,return_inverse=True)
    den=np.stack([np.bincount(g,weights=~y),np.bincount(g,weights=y)],axis=1)
    idx=np.random.default_rng(20261213).integers(len(den),size=(2000,len(den)))
    count=den[idx].sum(1)
    base=(q>pri)==y
    metrics=[];BS=[]
    for p in Q:
        h=(p>pri)==y
        s=np.stack([np.bincount(g,weights=h&~y),np.bincount(g,weights=h&y)],axis=1)
        BS.append((s[idx].sum(1)/count).mean(1))
        metrics.append(dict(ba=float((h[y].mean()+h[~y].mean())/2),brier=float(np.mean((p-y)**2)),
                            repair=int(sum(h&~base)),harm=int(sum(~h&base)),
                            ci=np.quantile(BS[-1]-BS[0],[.025,.975]).tolist()))
    assert len(y)==43800 and abs(metrics[0]["ba"]-.557142)<1e-5
    print(json.dumps(dict(metrics=metrics,coverage=len(k),train=len(j),n=len(y),long_vs_short=int(np.sum(np.any(V[0]!=V[1],axis=1))),weeks=len(den))))
if __name__=="__main__":main()
