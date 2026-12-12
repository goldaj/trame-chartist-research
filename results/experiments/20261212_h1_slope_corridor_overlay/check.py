from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from scipy.special import logit,expit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from research.token_grammar.wickchoir import read
H=3600; TRAIN_END=1483228800; END=1640995200
CUT_SHA='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
BTC_SHA='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
def encode(t,x):
    r=np.r_[0.,np.diff(x)]
    eps=np.full(len(x),1e-4)
    if len(x)>24:
        eps[24:]=np.maximum(1e-4,np.median(np.lib.stride_tricks.sliding_window_view(abs(r[1:]),24),axis=1))
    recent=np.zeros(len(t),int);last_a=-1;anchor=0;lo=-np.inf;hi=np.inf
    f=np.full((len(t),3),np.nan);f[:,2]=0
    run=0
    for j in range(1,len(t)):
        if t[j]-t[j-1]!=H:
            run=0;anchor=j;last_a=-1;lo=-np.inf;hi=np.inf
            continue
        run+=1
        if run<=24:
            anchor=j
            continue
        delta=x[j]-x[anchor];d=j-anchor
        low=(delta-eps[anchor])/d;high=(delta+eps[anchor])/d
        side=int(low>hi)-int(high<lo)
        if side:
            recent[j]=side
            anchor=j-1;last_a=j
            lo=x[j]-x[anchor]-eps[anchor];hi=x[j]-x[anchor]+eps[anchor]
        else:
            lo=max(lo,low);hi=min(hi,high)
        f[j]=(r[j],min(24,j-last_a)/24 if last_a>=0 else 1.,recent[last_a] if last_a>=0 else 0)
    return f,recent
def boot(t,y,gs):
    _,g=np.unique(t//(7*24*H),return_inverse=True)
    stats=np.asarray([np.stack([np.bincount(g,weights=(~y)&h),np.bincount(g,weights=y&h)],1) for h in gs])
    den=np.stack([np.bincount(g,weights=~y),np.bincount(g,weights=y)],1)
    ix=np.random.default_rng(20261212).integers(len(den),size=(2000,len(den)))
    b=(stats[:,ix,:].sum(2)/den[ix].sum(1)[None,:,:]).mean(-1)
    return {f'{i}-{j}':np.quantile(b[i]-b[j],[.025,.975]).tolist() for i,j in [(1,0),(2,0),(3,0),(2,1),(2,3)]}
if __name__=='__main__':
    t,a=read('H1',Path('input'),H); k=np.searchsorted(t,END)
    t,a=t[:k],a[:k]
    assert sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()==BTC_SHA
    x=np.log(a[:,3])
    f,side=encode(t,x)
    mid=len(t)//2
    g,gside=encode(t[:mid],x[:mid])
    np.testing.assert_array_equal(g,f[:mid]);np.testing.assert_array_equal(gside,side[:mid])
    mir,m=encode(t,-x)
    np.testing.assert_array_equal(m,-side)
    np.testing.assert_array_equal(mir[:,1],f[:,1])
    lg=np.searchsorted(t,t-24*H); goodlag=t[lg]==t-24*H
    f=np.c_[f,np.where(goodlag,f[lg,2],np.nan)]
    tr=(t[1:]<TRAIN_END)&(np.diff(t)==H)&np.isfinite(f[:-1]).all(1)
    ytr=(x[1:]>x[:-1])[tr]
    p=Path('exotic54/private_predictions.npz')
    assert sha256(p.read_bytes()).hexdigest()==CUT_SHA
    with np.load(p) as d:
        target,y,prior,q=(d[k] for k in ('t','y','prior','cut'))
    y=np.asarray(y,dtype=bool);j=np.searchsorted(t,target)
    np.testing.assert_array_equal(t[j],target);np.testing.assert_array_equal(t[j-1],target-H)
    np.testing.assert_array_equal(x[j]>x[j-1],y)
    G=f[j-1];g=np.isfinite(G).all(1);out=[q]
    for cols in ([0,1],[0,1,2],[0,1,3]):
        X=f[:-1][tr][:,cols];s=StandardScaler().fit(X)
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(s.transform(X),ytr)
        b=np.clip(lr.decision_function(s.transform(G[g][:,cols]))-lr.intercept_[0],-1,1)*.25
        v=q.copy();v[g]=expit(logit(q[g])+b)
        out.append(v)
    hit=(np.asarray(out)>prior)==y
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    assert len(y)==43800 and abs(w@hit[0]-.55714)<1e-5
    results={name:dict(BA=float(w@h),Brier=float(np.mean((v-y)**2)),
                 fixes=int((~hit[0]&h).sum()),harms=int((hit[0]&~h).sum()))
      for name,v,h in zip(('CUT','age','letter','lag24'),out,hit)}
    print(json.dumps(dict(metrics=results,ci=boot(target,y,hit),train=int(tr.sum()),monitor=len(y),
       supported=int(g.sum()),monitor_breaks=int((side[j-1]!=0).sum()),btc_sha256=BTC_SHA,cut_sha256=CUT_SHA),sort_keys=True))
