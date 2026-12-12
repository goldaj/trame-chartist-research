import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from closure_input import letters, tokenize, read
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import bars
from research.trame_parallel.valid_midnight_marker import check_midnight
DAY=86400
TRAIN_END=1483228800
MON_END=1640995200

def events(t,a):
    return [(t[j],entry[1],sum(entry[2]),entry[3]) for j,entry in tokenize(letters(t,a)) if entry[0]=='closed']

def features(t,a):
    dt,d=bars(t,a,DAY,3600)
    ts=np.array(events(t,a),dtype=np.int64)
    stamp=ts[:,0]
    left=np.searchsorted(stamp,dt-DAY,side='right')
    right=np.searchsorted(stamp,dt,side='right')
    dt0=np.searchsorted(dt,dt-DAY)
    prior=(dt[dt0]==dt-DAY)
    v=np.full((len(dt),6),np.nan)
    for k in np.flatnonzero(prior):
        l,r=left[k],right[k]
        area,length,residual=ts[l:r,1:].sum(0)
        age=(dt[k]-stamp[r-1])/3600 if r>l else 24.
        v[k,:5]=[np.log(d[k,3]/d[dt0[k],3]),r-l,age,area/max(length,1),residual/max(length,1)]
    v[prior,5]=v[dt0[prior],4]
    return dt,d[:,3],v

def boot(ts,y,prior,preds):
    _,inv=np.unique((ts-DAY).astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    stats=[]
    for q in preds:
        hit=(q>prior)==y
        stats.append(np.stack([np.bincount(inv,weights=~y&hit),np.bincount(inv,weights=y&hit)],1))
    stats=np.asarray(stats)
    den=np.stack([np.bincount(inv,weights=~y),np.bincount(inv,weights=y)],1)
    rng=np.random.default_rng(20261212)
    ix=rng.integers(len(den),size=(2000,len(den)))
    b=(stats[:,ix,:].sum(2)/den[ix].sum(1)[None,:,:]).mean(-1)
    return [np.quantile(b[k]-b[j],[.025,.975]).tolist() for k,j in [(1,0),(2,0),(3,0),(4,0),(3,2)]]

if __name__=='__main__':
    check_midnight(1577836800)
    t,a=read('H1',Path('input'),3600)
    j=int(np.searchsorted(t,MON_END)); t,a=t[:j],a[:j]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    x,p,F=features(t,a)
    half=len(t)//2
    xt,_,z=features(t[:half],a[:half])
    np.testing.assert_array_equal(x[:len(xt)],xt)
    np.testing.assert_array_equal(F[:len(xt)],z)
    use=(x[1:]<TRAIN_END)&(np.diff(x)==DAY)&np.isfinite(F[:-1]).all(1)
    ytr=(p[1:]>p[:-1])[use]
    d,ref=tr.daily_record(Path('.'),38)
    assert ref=='d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b'
    end,y,prior,q=(d[k] for k in ('t','y','prior','additive'))
    assert len(y)==1826 and y.dtype==bool and end.max()<MON_END
    k=np.searchsorted(x,end)
    np.testing.assert_array_equal(x[k],end)
    np.testing.assert_array_equal(x[k-1],end-DAY)
    np.testing.assert_array_equal(p[k]>p[k-1],y)
    G=F[k-1]
    result={};preds=[q]
    for name,cols in [('momentum',[0]),('geometry',[0,1,2,3]),('stack',[0,1,2,3,4]),('lag',[0,1,2,3,5])]:
        good=np.isfinite(G).all(1)
        assert good.all()
        train=F[:-1][use][:,cols]
        scl=StandardScaler().fit(train)
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(scl.transform(train),ytr)
        assert np.isfinite(lr.coef_).all()
        bump=np.clip(lr.decision_function(scl.transform(G[:,cols]))-lr.intercept_[0],-1,1)*.25
        preds.append(expit(logit(q)+bump))
        result[name]=dict(coef=lr.coef_[0].tolist())
    good=(q>prior)==y
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    for name,p in zip(['TWIN','momentum','geometry','stack','lag'],preds):
        hit=(p>prior)==y
        result.setdefault(name,{}).update(BA=float(w@hit),Brier=float(np.mean((p-y)**2)),
               fixes=int((hit&~good).sum()),harms=int((good&~hit).sum()))
    result.update(n=len(y),ntrain=len(ytr),days_closed=int((G[:,1]>0).sum()),bands=boot(end,y,prior,preds),read_sha256=pin)
    print(json.dumps(result,sort_keys=True))
