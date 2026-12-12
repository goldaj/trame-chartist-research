import json
from hashlib import sha256
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
from research.token_grammar.wickchoir import read
from research.s3r_d1.compass_d1 import daily,cohort,DAY
from research.s3r_d1.twin import encode
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
H=3600
D=86400
END=1640995200
SPLIT=1609459200
SEED=20261212
REFPIN='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
def day(x):return int(datetime.fromisoformat(x[:10]).replace(tzinfo=timezone.utc).timestamp())
def score(t,y,prior,pred):
    _,g=np.unique((t-D).astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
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
    return dict(blocks=len(den),n=len(y),scores=dict(zip(['TWIN','level','change','joint','calendar','lag'],out)),
           bands=[np.quantile(b[k]-b[j],[.025,.975]).tolist() for k,j in [(3,0),(3,4),(3,5)]])

def feats(t,fix,p):
    admits=fix+30*H
    j=np.searchsorted(admits,t,side='right')-1
    k=np.clip(j,0,len(fix)-1)
    age=t-admits[k]
    prev=np.maximum(0,k-7)
    ok=(j>=8)&(age>=0)&(age<D)&(fix[k]-fix[prev]==7*D)
    assert np.all(admits[k[ok]]<=t[ok])
    dv=np.r_[0,np.diff(p)]
    A=np.c_[abs(p),dv]
    return [p[k,None],dv[k,None],A[k],np.c_[age/H,np.eye(7)[((fix[k]//D)+3)%7]],A[prev]],ok,k

def fit(a,y):
    norm=np.maximum(1,a.std(axis=0))
    mean=a.mean(axis=0)
    x=np.c_[np.ones(len(a)),(a-mean)/norm]
    w=np.linalg.solve(x.T@x/len(y)+np.diag([0]+[.1]*a.shape[1]), x.T@y/len(y))
    return dict(mean=mean,norm=norm,weights=w,prior=float(y.mean()))
def predict(f,model):
    return np.clip(np.c_[np.ones(len(f)),(f-model['mean'])/model['norm']]@model['weights'],0,1)

def run():
    raw=Path('../tmp-world-usdt-reference/data_strict.json').read_bytes()
    assert sha256(raw).hexdigest()=='fe326bc1c6cd912f428646f46768f815b270211b5bd11cc0de88bc3824fcaa4c'
    j=json.loads(raw)['data'];assert all(x['asset']=='usdt' for x in j)
    fix=np.array([day(x['time'])+D for x in j])
    assert len(fix)==456 and (np.diff(fix)==D).all() and fix[-1]<END
    p=np.log([float(x['PriceUSD']) for x in j])*1e4
    a0=fix[20]+30*H
    _,ok,k=feats(np.array([a0-1,a0]),fix,p)
    assert k.tolist()==[19,20] and ok.all()
    t,a=read('H1',Path('input'),H)
    cap=int(np.searchsorted(t,END));t,a=t[:cap],a[:cap]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    td,px=daily(t-H,a[:,3]);tv,v=daily(t-H,a[:,4]);np.testing.assert_array_equal(td,tv)
    i=cohort(td);et=td[i+1];o=td[i];y=px[i+1,-1]>px[i,-1]
    np.testing.assert_array_equal(et,o+DAY);assert np.all(o%DAY==0)
    full=encode(td,px,i,v)['additive']
    fold=et<SPLIT-20*DAY;va=(et>=SPLIT)&(et<END)
    model=fit(full[fold],y[fold]);q=predict(full[va],model);pri=np.repeat(model['prior'],len(q))
    tr=fold&(o>=day('2020-10-01'))
    assert va.sum()==365
    F,keep,kt=feats(o[tr],fix,p)
    M,ok,k=feats(o[va],fix,p)
    cut=int(o[va][100])
    aa=fix+30*H<=cut
    K,kk,_=feats(o[va][:101],fix[aa],p[aa])
    np.testing.assert_array_equal(kk,ok[:101])
    for u,v in zip(K,M):np.testing.assert_array_equal(u[kk],v[:101][kk])
    yy=y[va];ytrain=y[tr][keep]
    Q=[q]
    for f,m in zip(F,M):
        sc=StandardScaler().fit(f[keep])
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(f[keep]),ytrain)
        g=q.copy()
        g[ok]=expit(logit(q[ok])+np.clip(lr.decision_function(sc.transform(m[ok]))-lr.intercept_[0],-1,1)*.25)
        Q.append(g)
    et=et[va]
    print(json.dumps(dict(train=int(keep.sum()),train_editions=len(np.unique(kt[keep])),eval_editions=len(np.unique(k[ok])),
        all=score(et,yy,pri,Q),matched=score(et[ok],yy[ok],pri[ok],[g[ok] for g in Q])),sort_keys=True))
if __name__=='__main__':run()
