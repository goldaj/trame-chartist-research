import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from research.token_grammar.wickchoir import read,bars
H=3600
END=1640995200
SPLIT=1483228800

def ema(x,n):
    y=x.copy();a=2/(n+1)
    for k in range(1,len(x)):y[k]=a*x[k]+(1-a)*y[k-1]
    return y
def rsi(x,n):
    d=np.diff(x,prepend=x[0]);g=np.maximum(d,0);l=np.maximum(-d,0)
    y=np.zeros_like(x)
    if len(x)<=n:return y
    u,v=g[1:n+1].mean(),l[1:n+1].mean()
    for k in range(n,len(x)):
        if k>n:u,v=((n-1)*u+g[k])/n,((n-1)*v+l[k])/n
        y[k]=(u-v)/(u+v) if u+v else 0
    return y
def lagret(x,n):
    y=np.zeros_like(x)
    y[n:]=np.log(x[n:]/x[:-n])
    return y
def panel(t,a,by):
    tb,xb=bars(t,a,by,H)
    want=4 if by==4*H else 3
    F=np.full((len(tb),want),np.nan)
    cuts=np.r_[0,np.flatnonzero(np.diff(tb)!=by)+1,len(tb)]
    for s,e in zip(cuts[:-1],cuts[1:]):
        if e-s<=200:continue
        hi,lo,c=xb[s:e,[1,2,3]].T
        if by==4*H:
            sma=np.lib.stride_tricks.sliding_window_view(c,200).mean(1)
            sma=np.r_[np.ones(199),sma]
            f=np.c_[lagret(c,180),np.log(c/sma),rsi(c,2),rsi(c,14)]
        else:
            width=np.lib.stride_tricks.sliding_window_view
            u=width(hi,14).max(1);v=width(lo,14).min(1)
            osc=np.divide(2*c[13:]-u-v,u-v,out=np.zeros_like(u),where=u>v)
            f=np.c_[np.log(ema(c,50)/ema(c,200)),lagret(c,20),np.r_[np.zeros(13),osc]]
        F[s+200:e]=f[200:]
    return tb,F
def align(tb,f,origin,by,lag):
    ts=origin//by*by-lag*by
    k=np.minimum(np.searchsorted(tb,ts),len(tb)-1)
    ok=(tb[k]==ts)&np.isfinite(f[k]).all(1)
    return f[k],ok
def feature(t,a,o):
    h,F=panel(t,a,4*H);d,G=panel(t,a,24*H)
    x,xv=align(h,F,o,4*H,0);y,yv=align(d,G,o,24*H,0)
    a,av=align(h,F,o,4*H,1);b,bv=align(d,G,o,24*H,1)
    joint=np.c_[x,y]
    return [x,y,joint,np.sign(joint),np.c_[a,b]],xv&yv&av&bv
def paired(t,y,prior,pred):
    _,g=np.unique((t-H).astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    stats=[]
    den=np.stack([np.bincount(g,weights=~y),np.bincount(g,weights=y)],1)
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    base=(pred[0]>prior)==y
    out=[]
    for q in pred:
        hit=(q>prior)==y
        stats.append(np.stack([np.bincount(g,weights=hit&~y),np.bincount(g,weights=hit&y)],1))
        out.append(dict(BA=float(w@hit),Brier=float(np.mean((q-y)**2)),fixes=int((hit&~base).sum()),harms=int((base&~hit).sum())))
    ix=np.random.default_rng(20261212).integers(len(den),size=(2000,len(den)))
    count=den[ix].sum(1)
    ok=(count>0).all(1)
    b=(np.asarray(stats)[:,ix[ok],:].sum(2)/count[ok][None,:,:]).mean(-1)
    return dict(blocks=len(den),n=len(y),scores=dict(zip(['CUT','clock','joint','joint_clock','joint_relabel'],out)),
           bands=[np.quantile(b[k]-b[j],[.025,.975]).tolist() for k,j in [(1,0),(2,0),(3,0),(3,2),(3,1)]])
if __name__=='__main__':
    assert np.all(rsi(np.arange(20.),2)[2:]==1) and np.all(rsi(np.ones(20),14)==0)
    t,a=read('H1',Path('input'),H)
    cap=int(np.searchsorted(t,END));t,a=t[:cap],a[:cap]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    train=(t[1:]<SPLIT)&(np.diff(t)==H)
    F,keep=feature(t,a,t[:-1][train])
    ytr=(a[1:,3]>a[:-1,3])[train][keep]
    file=Path('exotic54/private_predictions.npz')
    assert sha256(file.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    d=np.load(file,allow_pickle=False)
    end,y,prior,q=(d[k] for k in ('t','y','prior','cut'))
    assert len(y)==43800 and y.dtype==bool and end.max()<END
    k=np.searchsorted(t,end)
    assert np.array_equal(t[k-1],end-H) and np.array_equal(t[k],end)
    assert np.array_equal(a[k,3]>a[k-1,3],y)
    G,ok=feature(t,a,end-H)
    assert ok.any()
    m=len(end)//2
    P,mask=feature(t[:k[m]],a[:k[m]],end[:m]-H)
    np.testing.assert_array_equal(mask,ok[:m])
    for subset,full in zip(P,G):np.testing.assert_array_equal(subset[mask],full[:m][mask])
    def clock(o, shift=0):
        h=(o//H)%24
        ix=(h//4)*4+((h%4+shift)%4)
        return np.eye(24)[ix]
    orig_tr=t[:-1][train]
    orig_mon=end-H
    x=clock(orig_tr);z=clock(orig_mon)
    F=[x,F[2],np.c_[F[2],x],np.c_[F[2],clock(orig_tr,2)]]
    G=[z,G[2],np.c_[G[2],z],np.c_[G[2],clock(orig_mon,2)]]
    preds=[q]
    for f,g in zip(F,G):
        train=f[keep];sc=StandardScaler().fit(train)
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(train),ytr)
        v=q.copy()
        bump=np.clip(lr.decision_function(sc.transform(g[ok]))-lr.intercept_[0],-1,1)*.25
        v[ok]=expit(logit(q[ok])+bump)
        assert np.array_equal(v[~ok],q[~ok])
        preds.append(v)
    np.testing.assert_allclose(preds[3],preds[4],atol=2e-8,rtol=0)
    assert np.array_equal(preds[3]>prior,preds[4]>prior)
    print(json.dumps(dict(ntrain=len(ytr),all=paired(end,y,prior,preds),
         matched=paired(end[ok],y[ok],prior[ok],[q[ok] for q in preds])),sort_keys=True))
