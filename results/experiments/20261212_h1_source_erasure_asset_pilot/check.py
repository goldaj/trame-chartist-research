import json
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from source_input import read,H,END
from duration_input import packets,stream,estimate,SEED,SPLIT
from daily_input import segment
from research.token_grammar import triscope as tr

def states(grid,P,hazard):
    events={t:(n,e,g) for t,n,e,g in segment(grid,P,hazard)}
    f={};last=None
    for t,p in zip(grid,P):
        if None in p:
            last=None; continue
        if t in events:last=(t,*events[t])
        if last is None or t-last[0]>=8*H:
            f[t]=[8,0,0,0]
        else:
            f[t]=[(t-last[0])//H,*last[1:]]
    return f

def features(grid,P,h):
    r=states(grid,P,None);s=states(grid,P,h)
    assert r.keys()==s.keys()
    q={}
    for t,p in zip(grid,P):
        if t in r:
            b,e,g=[z[0] for z in p]
            q[t]=([b],[b,b*e,b*g,p[0][1]],[b,*r[t]],[b,*s[t]])
    return q

def score(t,y,prior,pred):
    _,g=np.unique(((t-H)//86400+3)//7,return_inverse=True)
    stats=[]
    den=np.stack([np.bincount(g,weights=~y),np.bincount(g,weights=y)],1)
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    base=(pred[0]>prior)==y
    out=[]
    for q in pred:
        hit=(q>prior)==y
        stats.append(np.stack([np.bincount(g,weights=hit&~y),np.bincount(g,weights=hit&y)],1))
        out.append(dict(BA=float(w@hit),Brier=float(np.mean((q-y)**2)),fixes=int((hit&~base).sum()),harms=int((base&~hit).sum())))
    ix=np.random.default_rng(SEED).integers(len(den),size=(2000,len(den)))
    count=den[ix].sum(1)
    ok=(count>0).all(1)
    b=(np.asarray(stats)[:,ix[ok],:].sum(2)/count[ok][None,:,:]).mean(-1)
    return dict(blocks=len(den),n=len(y),scores=dict(zip(['CUT','momentum','table','platform','witness'],out)),
           bands=[np.quantile(b[k]-b[j],[.025,.975]).tolist() for k,j in [(1,0),(2,0),(3,0),(4,0),(3,4)]])

if __name__=='__main__':
    grid,P,_=packets()
    delay=[(None,)*3]+P[:-1]
    cut=(SPLIT-grid[0])//H
    h,risk,_=estimate(stream(grid[:cut],delay[:cut]))
    assert risk.tolist()==[0,1368,1366,802,404,199,114,53,22]
    trf=features(grid[:cut],delay[:cut],h)
    mon=features(grid[cut:],delay[cut:],h)
    prefix=features(grid[cut:cut+2000],delay[cut:cut+2000],h)
    assert prefix=={t:v for t,v in mon.items() if t<grid[cut+2000]}
    tt,xx=read('H1',Path('input'),H)
    cap=np.searchsorted(tt,END)
    t,x=tt[:cap],xx[:cap]
    close=dict(zip(t,x[:,3]))
    train=sorted(o for o in trf if o+H<SPLIT and o in close and o+H in close)
    ytr=np.array([close[o+H]>close[o] for o in train])
    data,ref=tr.hourly(Path('.'),54)
    assert ref=='b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381'
    end,y,prior,q=(data[k] for k in ('t','y','prior','cut'))
    subset=(end-H>=SPLIT)&(end<END)
    end,y,prior,q=(a[subset] for a in (end,y,prior,q))
    assert y.dtype==bool and np.all(end%H==0)
    np.testing.assert_array_equal([close[t]>close[t-H] for t in end],y)
    ok=np.array([t-H in mon for t in end])
    preds=[q]
    for k in range(4):
        F=np.array([trf[o][k] for o in train]);G=np.array([mon[t-H][k] for t in end[ok]])
        norm=StandardScaler().fit(F)
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(norm.transform(F),ytr)
        v=q.copy()
        bump=np.clip(lr.decision_function(norm.transform(G))-lr.intercept_[0],-1,1)*.25
        v[ok]=expit(logit(q[ok])+bump)
        assert np.array_equal(v[~ok],q[~ok])
        preds.append(v)
    print(json.dumps(dict(ntrain=len(ytr),all=score(end,y,prior,preds),
         matched=score(end[ok],y[ok],prior[ok],[q[ok] for q in preds])),sort_keys=True))
