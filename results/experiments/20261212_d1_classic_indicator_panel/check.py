import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from tech_input import H,SPLIT,END,read,bars,rsi,feature,tr
from research.trame_parallel.valid_midnight_marker import check_midnight
DAY=24*H

def paired(t,y,prior,pred):
    _,g=np.unique((t-DAY).astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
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
    return dict(blocks=len(den),n=len(y),scores=dict(zip(['TWIN','H4','D1','joint','signs','lag'],out)),
           bands=[np.quantile(b[k]-b[j],[.025,.975]).tolist() for k,j in [(1,0),(2,0),(3,0),(4,0),(5,0),(3,5)]])
if __name__=='__main__':
    check_midnight(1577836800)
    assert np.all(rsi(np.arange(20.),2)[2:]==1) and np.all(rsi(np.ones(20),14)==0)
    t,a=read('H1',Path('input'),H)
    cap=int(np.searchsorted(t,END));t,a=t[:cap],a[:cap]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    z,values=bars(t,a,DAY,H)
    train=(z[1:]<SPLIT)&(np.diff(z)==DAY)
    F,keep=feature(t,a,z[:-1][train])
    ytr=(values[1:,3]>values[:-1,3])[train][keep]
    d,ref=tr.daily_record(Path('.'),38)
    assert ref=='d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b'
    end,y,prior,q=(d[k] for k in ('t','y','prior','additive'))
    assert len(y)==1826 and y.dtype==bool and end.max()<END
    k=np.searchsorted(z,end)
    assert np.array_equal(z[k-1],end-DAY) and np.array_equal(z[k],end)
    assert np.array_equal(values[k,3]>values[k-1,3],y)
    G,ok=feature(t,a,end-DAY)
    assert ok.any()
    m=len(end)//2
    cutoff=np.searchsorted(t,end[m])
    P,mask=feature(t[:cutoff],a[:cutoff],end[:m]-DAY)
    np.testing.assert_array_equal(mask,ok[:m])
    for subset,full in zip(P,G):np.testing.assert_array_equal(subset[mask],full[:m][mask])
    preds=[q]
    for f,g in zip(F,G):
        train=f[keep];sc=StandardScaler().fit(train)
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(train),ytr)
        v=q.copy()
        bump=np.clip(lr.decision_function(sc.transform(g[ok]))-lr.intercept_[0],-1,1)*.25
        v[ok]=expit(logit(q[ok])+bump)
        assert np.array_equal(v[~ok],q[~ok])
        preds.append(v)
    print(json.dumps(dict(ntrain=len(ytr),all=paired(end,y,prior,preds),
         matched=paired(end[ok],y[ok],prior[ok],[q[ok] for q in preds])),sort_keys=True))
