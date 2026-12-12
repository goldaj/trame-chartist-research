import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from research.s3r_d1.compass_d1 import daily,cohort,DAY,END
from research.s3r_d1.twin import encode
from research.token_grammar.wickchoir import read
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
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from decimal import Decimal
def dt(s):
    return int(datetime.fromisoformat(s[:10]).replace(tzinfo=timezone.utc).timestamp())
YEARS=(2015,2016,2017,2021)
CHANGE=dt('2021-12-06')
def inputs(root):
    r=[];hashes={};counts={}
    for year in YEARS:
        raw=(root/f'{year}.xml').read_bytes()
        hashes[year]=sha256(raw).hexdigest()
        out=[]
        for e in ET.fromstring(raw).iter():
            m={k.tag.split('}')[-1]:k.text for k in e}
            if 'NEW_DATE' not in m:continue
            u=m['NEW_DATE']; assert int(u[:4])==year
            if any(not m.get(f'TC_{k}YEAR') for k in (5,10,30)):continue
            out.append((dt(u),[float(Decimal(m[f'TC_{k}YEAR'])*100) for k in (5,10,30)]))
        out.sort(key=lambda x:x[0])
        assert 235<len(out)<262 and len({d for d,_ in out})==len(out)
        counts[year]=len(out);r+=out
    days=np.array([v[0] for v in r]);a=np.array([v[1] for v in r])
    assert np.all(np.diff(days)>0)
    # First five sessions after data gaps and the first five under the
    # new construction method cannot supply same-regime 5-session changes.
    ok=np.zeros(len(days),dtype=bool)
    for k in range(5,len(days)):
        ok[k]=(np.diff(days[k-5:k+1]).max()<=4*DAY and not days[k-5]<CHANGE<=days[k])
    f=np.c_[a[:,1],a[:,1]-np.roll(a[:,1],1),a[:,1]-np.roll(a[:,1],5),a[:,1]-a[:,0],a[:,2]-a[:,1]]
    return days,f,ok,hashes,counts
def align(o,days,f,usable):
    t=days+DAY+6*H
    idx=np.searchsorted(t,o,side='right')-1
    u=np.clip(idx,0,len(t)-1);p=np.clip(idx-1,0,len(t)-1)
    guard=(idx>0)&usable[u]&usable[p]&(o-t[u]<4*DAY)&(days[u]-days[p]<=4*DAY)
    ages=(o-t[u])/DAY
    hourOnly=np.c_[ages,np.eye(7)[((days[u]//DAY)+3)%7]]
    return [f[u,:1],f[u,1:3],f[u,3:],f[u],hourOnly,f[p]],guard
def calc(y,q,prior,t,P):
    h=(np.asarray(P)>prior)==y
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    _,g=np.unique(t.astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    stats=np.asarray([np.stack([np.bincount(g,weights=i&~y),np.bincount(g,weights=i&y)],1) for i in h])
    den=np.stack([np.bincount(g,weights=~y),np.bincount(g,weights=y)],1)
    ix=np.random.default_rng(20261212).integers(len(den),size=(2000,len(den)))
    count=den[ix].sum(1); ix=ix[(count>0).all(1)];count=den[ix].sum(1)
    b=(stats[:,ix,:].sum(2)/count[None,:,:]).mean(-1)
    keys=('base','level','change','slope','all','calendar','lag')
    return dict(n=len(t),blocks=len(den),scores={k:dict(BA=float(w@a),Brier=float(np.mean((p-y)**2)),fixes=int((a&~h[0]).sum()),harms=int((~a&h[0]).sum()),deltaCI=np.quantile(b[j]-b[0],[.025,.975]).tolist()) for j,(k,p,a) in enumerate(zip(keys,P,h))}, all_vs_lag=np.quantile(b[4]-b[6],[.025,.975]).tolist())
def run(mode,days,f,ok):
    t,a=read('H1',Path('input'),H)
    cap=int(np.searchsorted(t,END));t,a=t[:cap],a[:cap]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    if mode=='h1':
        tr=(t[1:]>=dt('2015-01-01'))&(t[1:]<TRAIN_END)&(np.diff(t)==H)
        otrain=t[:-1][tr];ytrain=(a[1:,3]>a[:-1,3])[tr]
        file=Path('exotic54/private_predictions.npz')
        assert sha256(file.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
        d=np.load(file,allow_pickle=False)
        z,y,prior,q=(d[k] for k in ('t','y','prior','cut'))
        idx=np.searchsorted(t,z)
        assert np.array_equal(t[idx-1],z-H) and np.array_equal(t[idx],z)
        assert np.array_equal(y,a[idx,3]>a[idx-1,3]) and len(z)==43800
        o=z-H
    else:
        check_midnight(1577836800)
        td,p=daily(t-H,a[:,3]);tv,v=daily(t-H,a[:,4]);np.testing.assert_array_equal(td,tv)
        i=cohort(td);z=td[i+1];o=td[i];y=p[i+1,-1]>p[i,-1]
        assert np.array_equal(o+DAY,z) and np.all(o%DAY==0)
        tr=(z>=dt('2015-01-01'))&(z<TRAIN_END-20*DAY)
        otrain=o[tr];ytrain=y[tr]
        full=encode(td,p,i,v)['additive'];q=[];prior=[]
        for yr in range(2017,2022):
            start=dt(f'{yr}-01-01');end=dt(f'{yr+1}-01-01')
            tr0=z<start-20*DAY;va=(z>=start)&(z<end)
            m=fit(full[tr0],y[tr0]);q.extend(predict(full[va],m));prior.extend([m['prior']]*int(va.sum()))
        va=z>=TRAIN_END
        y,o,q,prior=y[va],o[va],np.array(q),np.array(prior)
        assert len(o)==1826
    F,keep=align(otrain,days,f,ok);G,has=align(o,days,f,ok)
    # Exact admission boundary: before 06:00 UTC next day the index stays on an older session.
    assert np.searchsorted(days+DAY+6*H,days[10]+DAY+6*H-1,side='right')==10
    assert np.searchsorted(days+DAY+6*H,days[10]+DAY+6*H,side='right')==11
    outputs=[q]
    for a,b in zip(F,G):
        train=a[keep];val=b[has];sc=StandardScaler().fit(train)
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(train),ytrain[keep])
        g=q.copy()
        bump=np.clip(lr.decision_function(sc.transform(val))-lr.intercept_[0],-1,1)*.25
        g[has]=expit(logit(q[has])+bump);outputs.append(g)
    return dict(training=int(keep.sum()),complete=calc(y,q,prior,o,outputs),
        matched=calc(y[has],q[has],prior[has],o[has],[g[has] for g in outputs]))
if __name__=='__main__':
    mode=sys.argv[1];assert mode in ('h1','d1')
    days,f,ok,hashes,counts=inputs(Path(sys.argv[2]))
    print(json.dumps(dict(mode=mode,sha=hashes,counts=counts,**run(mode,days,f,ok)),sort_keys=True))
