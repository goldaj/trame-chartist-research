import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from closure_input import letters, tokenize, read
from research.token_grammar import triscope as tr
TRAIN_END=1483228800
MON_END=1640995200

def features(t,rows,origin,z=None):
    e=[]; prev=0
    for i,rec in tokenize(letters(t,rows) if z is None else z):
        if rec[0]=='closed':
            _,area,bag,n=rec
            f=(area,sum(bag),sum(bag[:2]),n,prev)
            prev=n
        else:
            f=None
            prev=0
        e.append((t[i],f))
    stamp=np.array([x[0] for x in e])
    v=np.array([x[1] or [np.nan]*5 for x in e])
    pos=np.searchsorted(stamp,origin,side='right')-1
    k=np.maximum(pos,0)
    age=(origin-stamp[k])/3600
    ok=(pos>=0)&(age>=0)&(age<=4)&np.isfinite(v[k,0])
    return np.c_[age,v[k]],ok

def boot(ts,y,prior,preds):
    months,inv=np.unique((ts-3600).astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    stats=[]
    for q in preds:
        hit=(q>prior)==y
        stats.append(np.stack([np.bincount(inv,weights=~y&hit),np.bincount(inv,weights=y&hit)],1))
    stats=np.asarray(stats)
    den=np.stack([np.bincount(inv,weights=~y),np.bincount(inv,weights=y)],1)
    rng=np.random.default_rng(20261212)
    ix=rng.integers(len(months),size=(2000,len(months)))
    b=(stats[:,ix,:].sum(2)/den[ix].sum(1)[None,:,:]).mean(-1)
    return [np.quantile(b[k]-b[j],[.025,.975]).tolist() for k,j in [(1,0),(2,0),(3,0),(2,1)]]

if __name__=='__main__':
    t,a=read('H1',Path('input'),3600)
    j=int(np.searchsorted(t,MON_END))
    t,a=t[:j],a[:j]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    i=int(np.searchsorted(t,TRAIN_END))
    et,ea=t[:i],a[:i]
    F,keep=features(et,ea,et[:-1])
    keep&=np.diff(et)==3600
    ytr=(ea[1:,3]>ea[:-1,3])[keep]
    assert et[1:][keep].max()<TRAIN_END
    dt,ref=tr.hourly(Path('.'),54)
    assert ref=='b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381'
    end,y,prior,q=(dt[k] for k in ('t','y','prior','cut'))
    assert len(y)==43800 and y.dtype==bool and end.max()<MON_END
    ix=np.searchsorted(t,end)
    np.testing.assert_array_equal(t[ix],end)
    np.testing.assert_array_equal(t[ix-1],end-3600)
    np.testing.assert_array_equal(a[ix,3]>a[ix-1,3],y)
    z=letters(t,a)
    G,ok=features(t[i:],a[i:],end-3600,z[i:])
    assert ok.sum()==8161
    k=len(end)//2
    P,mask=features(t[i:ix[k]],a[i:ix[k]],end[:k]-3600,letters(t[:ix[k]],a[:ix[k]])[i:])
    np.testing.assert_array_equal(P[mask],G[:k][mask]); np.testing.assert_array_equal(mask,ok[:k])
    result={};preds=[q]
    for name,cols in [('geometry',[0,1,2,3]),('stack',[0,1,2,3,4]),('lag',[0,1,2,3,5])]:
        scl=StandardScaler().fit(F[keep][:,cols])
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(scl.transform(F[keep][:,cols]),ytr)
        assert np.isfinite(lr.coef_).all()
        bump=np.clip(lr.decision_function(scl.transform(G[ok][:,cols]))-lr.intercept_[0],-1,1)*.25
        v=q.copy()
        v[ok]=expit(logit(q[ok])+bump)
        assert np.array_equal(v[~ok],q[~ok])
        preds.append(v)
        result[name]=dict(coef=lr.coef_[0].tolist())
    good=(q>prior)==y
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    for name,p in zip(['CUT','geometry','stack','lag'],preds):
        hit=(p>prior)==y
        result.setdefault(name,{}).update(BA=float(w@hit),Brier=float(np.mean((p-y)**2)),
               fixes=int((hit&~good).sum()),harms=int((good&~hit).sum()))
    result.update(n=len(y),ntrain=len(ytr),active=int(ok.sum()),bands=boot(end,y,prior,preds),read_sha256=pin)
    print(json.dumps(result,sort_keys=True))
