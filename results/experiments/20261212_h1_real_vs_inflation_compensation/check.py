import csv,json
from collections import Counter
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.wickchoir import read
H=3600
FIRST=1598918400
END=1640995200

import sys
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
SPLIT=1609459200
SEED=20261212
REFPIN='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'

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
    return dict(blocks=len(den),n=len(y),scores=dict(zip(['CUT','nominal','real','comp','pair','point','certificate','lag'],out)),
           bands=[np.quantile(b[k]-b[j],[.025,.975]).tolist() for k,j in [(1,0),(2,0),(3,0),(4,0),(5,0),(6,0),(7,0),(6,4),(6,5),(4,7)]])




from datetime import datetime,timezone
from decimal import Decimal
DAY=86400
def day(x): return int(datetime.fromisoformat(x).replace(tzinfo=timezone.utc).timestamp())
def table(path):
    b=path.read_bytes()
    assert sha256(b).hexdigest()=='d1111ffb985ea76a3291f0f006cca652c8f8126811e932182b507e2ce86f695d'
    rows=list(csv.DictReader(b.decode('utf-8-sig').splitlines()))
    t=np.array([day(datetime.strptime(x['date'],'%m/%d/%Y').date().isoformat()) for x in rows])
    assert len(t)==251 and t.min()==day('2020-10-01') and t.max()==day('2021-09-30')
    assert np.all(np.diff(t)>0)
    a=np.array([[int(100*Decimal(x[f'{k}_hs_cmt_10yr'])) for k in ('nominal','real')] for x in rows])
    return t[1:]+DAY+6*H,np.diff(a,axis=0),np.diff(t)<=4*DAY
def strict(x,h):return np.sign(x)*(np.abs(x)>h)
def features(o,ts,r,good):
    j=np.searchsorted(ts,o,side='right')-1
    v=np.clip(j,0,len(ts)-1);p=np.clip(j-1,0,len(ts)-1)
    n,a=r[v].T;n0,a0=r[p].T;b=n-a
    z=np.sign(n*(2*a-n))
    cert=strict(n,1)*strict(2*a-n,3)
    assert np.all((cert==0)|(cert==z))
    F=[n[:,None],a[:,None],b[:,None],np.c_[a,b],np.c_[a,b,z],np.c_[a,b,cert],np.c_[a0,n0-a0]]
    ok=(j>0)&good[v]&good[p]&(o-ts[v]<4*DAY)&(ts[v]-ts[p]<=4*DAY)
    return F,ok,v,cert
if __name__=='__main__':
    ts,r,good=table(Path(sys.argv[1]))
    t,a=read('H1',Path('input'),H)
    cap=int(np.searchsorted(t,END));t,a=t[:cap],a[:cap]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    f=Path('exotic54/private_predictions.npz')
    assert sha256(f.read_bytes()).hexdigest()==REFPIN
    rr=np.load(f,allow_pickle=False)
    et,y,pri,q=(rr[k] for k in ('t','y','prior','cut'))
    assert len(y)==43800 and et.max()<END
    m=(et-H>=SPLIT)&(et<day('2021-10-01'))
    et,y,pri,q=(x[m] for x in (et,y,pri,q))
    i=np.searchsorted(t,et); assert np.all(t[i-1]+H==et) and np.all(t[i]==et)
    np.testing.assert_array_equal(y,a[i,3]>a[i-1,3])
    tr=(t[1:]<SPLIT-DAY)&(t[:-1]>=day('2020-10-01'))&(np.diff(t)==H)
    F,keep,_,_=features(t[:-1][tr],ts,r,good)
    oo=et-H
    M,ok,v,cert=features(oo,ts,r,good)
    assert (ts[v[ok]]<=oo[ok]).all()
    limit=ts<=oo[1000]
    P,p,_,_=features(oo[:1001],ts[limit],r[limit],good[limit])
    np.testing.assert_array_equal(ok[:1001],p)
    for x,z in zip(P,M):np.testing.assert_array_equal(x[p],z[:1001][p])
    ytrain=(a[1:,3]>a[:-1,3])[tr][keep]
    Q=[q]
    for f,m in zip(F,M):
        sc=StandardScaler().fit(f[keep])
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(f[keep]),ytrain)
        g=q.copy()
        g[ok]=expit(logit(q[ok])+np.clip(lr.decision_function(sc.transform(m[ok]))-lr.intercept_[0],-1,1)*.25)
        Q.append(g)
    print(json.dumps(dict(train=int(keep.sum()),source_editions=int(len(np.unique(v[ok]))),
        certified_hours=int((cert[ok]!=0).sum()),all=score(et,y,pri,Q),
        matched=score(et[ok],y[ok],pri[ok],[g[ok] for g in Q])),sort_keys=True))
