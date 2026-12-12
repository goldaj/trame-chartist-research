import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from research.s3r_d1.compass_d1 import daily,cohort,DAY,END
from research.s3r_d1.twin import encode
from research.token_grammar.wickchoir import read,bars
from research.trame_parallel.valid_midnight_marker import check_midnight


H=3600
TRAIN_END=1483228800
def fit(a,y):
    norm=np.maximum(1,a.std(axis=0))
    mean=a.mean(axis=0)
    x=np.c_[np.ones(len(a)),(a-mean)/norm]
    w=np.linalg.solve(x.T@x/len(y)+np.diag([0]+[.1]*a.shape[1]), x.T@y/len(y))
    return dict(mean=mean,norm=norm,weights=w,prior=float(y.mean()))
def predict(f,model):
    return np.clip(np.c_[np.ones(len(f)),(f-model['mean'])/model['norm']]@model['weights'],0,1)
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
def bootstrap(target,y,hit):
    _,g=np.unique((target-DAY).astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    stats=np.asarray([np.stack([np.bincount(g,weights=h&~y),np.bincount(g,weights=h&y)],1) for h in hit])
    den=np.stack([np.bincount(g,weights=~y),np.bincount(g,weights=y)],1)
    ix=np.random.default_rng(20261212).integers(len(den),size=(2000,len(den)))
    b=(stats[:,ix,:].sum(2)/den[ix].sum(1)[None,:,:]).mean(-1)
    return {f'{i}-{j}':np.quantile(b[i]-b[j],[.025,.975]).tolist() for i,j in [(1,0),(2,0),(3,0),(4,0),(3,1),(3,2),(3,4)]}
def feature(t,a,origin):
    h,F=panel(t,a,4*H);d,G=panel(t,a,DAY)
    x,xv=align(h,F,origin,4*H,0);y,yv=align(d,G,origin,DAY,0)
    u,uv=align(h,F,origin,4*H,6);v,vv=align(d,G,origin,DAY,1)
    return [x,y,np.c_[x,y],np.c_[u,v]],xv&yv&uv&vv
if __name__=='__main__':
    check_midnight(1577836800)
    t,a=read('H1',Path('input'),H)
    cap=int(np.searchsorted(t,END));t,a=t[:cap],a[:cap]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    td,p=daily(t-H,a[:,3]);tv,v=daily(t-H,a[:,4])
    np.testing.assert_array_equal(td,tv)
    i=cohort(td);target=td[i+1];y=p[i+1,-1]>p[i,-1];origin=td[i]
    np.testing.assert_array_equal(origin+DAY,target)
    assert np.all(origin%DAY==0) and target.max()<END
    F,keep=feature(t,a,origin)
    mid=len(origin)//2
    source=int(np.searchsorted(t,origin[mid-1],side='right'))
    F2,K2=feature(t[:source],a[:source],origin[:mid])
    np.testing.assert_array_equal(keep[:mid],K2)
    for left,right in zip(F,F2):np.testing.assert_array_equal(left[:mid][K2],right[K2])
    full=encode(td,p,i,v)['additive']
    mon=target>=TRAIN_END
    quote=[];prior=[]
    for yr in range(2017,2022):
        s=int(np.datetime64(str(yr),'s').astype(int));e=int(np.datetime64(str(yr+1),'s').astype(int))
        tr=target<s-20*DAY;va=(s<=target)&(target<e)
        model=fit(full[tr],y[tr])
        quote.extend(predict(full[va],model))
        prior.extend([model['prior']]*int(va.sum()))
    ymon=y[mon];q=np.asarray(quote);prior=np.asarray(prior)
    weight=np.where(ymon,.5/ymon.sum(),.5/(~ymon).sum())
    assert len(ymon)==1826 and abs(weight@((q>prior)==ymon)-.54521)<1e-5
    outputs=[q]
    tr=(target<TRAIN_END-20*DAY)&keep
    has=keep[mon]
    for f in F:
        train=f[tr];val=f[mon][has]
        scl=StandardScaler().fit(train)
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(scl.transform(train),y[tr])
        bump=np.clip(lr.decision_function(scl.transform(val))-lr.intercept_[0],-1,1)*.25
        g=q.copy();g[has]=expit(logit(q[has])+bump)
        outputs.append(g)
    h=(np.asarray(outputs)>prior)==ymon
    out={n:{'BA':float(weight@g),'Brier':float(np.mean((prob-ymon)**2)),
            'fixes':int((~h[0]&g).sum()),'harms':int((h[0]&~g).sum())}
          for n,prob,g in zip(('TWIN','H4','D1','joint','lag24'),outputs,h)}
    print(json.dumps(dict(metrics=out,CI=bootstrap(target[mon],ymon,h),
       n=len(ymon),matched=int(has.sum()),ntrain=int(tr.sum()),sha=pin),sort_keys=True))
