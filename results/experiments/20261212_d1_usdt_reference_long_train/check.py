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
    data=[]
    for name,pin,n in [
        ('early','7d5692ab7f5c84479afc976357fa54496ad1d25c7b4f52ff5f2d3d5a7a80a7b3',1369),
        ('data_strict','fe326bc1c6cd912f428646f46768f815b270211b5bd11cc0de88bc3824fcaa4c',456)]:
        raw=Path('../tmp-world-usdt-reference/'+name+'.json').read_bytes()
        assert sha256(raw).hexdigest()==pin
        rows=json.loads(raw)['data']; assert len(rows)==n and all(r['asset']=='usdt' for r in rows)
        data+=rows
    fix=np.array([day(r['time'])+D for r in data])
    assert len(fix)==1825 and (np.diff(fix)==D).all() and fix[-1]<END
    p=np.log([float(r['PriceUSD']) for r in data])*1e4
    t,a=read('H1',Path('../trame-btc/input'),H)
    cap=int(np.searchsorted(t,END));t,a=t[:cap],a[:cap]
    assert sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    td,px=daily(t-H,a[:,3]);tv,v=daily(t-H,a[:,4]);np.testing.assert_array_equal(td,tv)
    i=cohort(td);et=td[i+1];o=td[i];y=px[i+1,-1]>px[i,-1]
    np.testing.assert_array_equal(et,o+DAY);assert np.all(o%DAY==0)
    full=encode(td,px,i,v)['additive']
    X, ok, k=feats(o,fix,p)
    cut=day('2020-06-01')
    sub=fix+30*H<=cut
    K,kk,_=feats(o[o<=cut],fix[sub],p[sub])
    np.testing.assert_array_equal(kk,ok[o<=cut])
    for u,w in zip(K,X):np.testing.assert_array_equal(u[kk],w[o<=cut][kk])
    assert np.all(fix[k[ok]]+30*H<=o[ok])
    shortfx=fix>=day('2020-10-02')
    SX,sk,ks=feats(o,fix[shortfx],p[shortfx])
    long=ok&(et<day('2020-01-01')-20*DAY)
    short=sk&(et<SPLIT-20*DAY)&(o>=day('2020-10-01'))
    def train(pool,features):
        fits=[]
        for f in features:
            sc=StandardScaler().fit(f[pool])
            lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(f[pool]),y[pool])
            fits.append((sc,lr))
        return fits
    L=train(long,X);S=train(short,SX)
    report={'train_long':int(long.sum()),'train_short':int(short.sum())}
    for year in (2020,2021):
        beg=day(f'{year}-01-01'); end=day(f'{year+1}-01-01')
        va=(et>=beg)&(et<end); fold=et<beg-20*DAY
        ref=fit(full[fold],y[fold]);q=predict(full[va],ref);pri=np.repeat(ref['prior'],len(q))
        matched=ok[va]&(sk[va] if year==2021 else True)
        def apply(pairs,features):
            Q=[q]
            for (sc,lr),f in zip(pairs,features):
                g=q.copy()
                g[matched]=expit(logit(q[matched])+np.clip(lr.decision_function(sc.transform(f[va][matched]))-lr.intercept_[0],-1,1)*.25)
                Q.append(g)
            return Q
        a1=apply(L,X);b1=apply(S,SX) if year==2021 else None
        report[str(year)]={'matched':int(matched.sum()),'long':score(et[va],y[va],pri,a1)}
        if b1 is not None:
            report[str(year)]['short']=score(et[va],y[va],pri,b1)
            report[str(year)]['paired_long_minus_short_joint_ci']=score(et[va],y[va],pri,[q,q,q,a1[3],b1[3],q])['bands'][1]
    print(json.dumps(report,sort_keys=True))
if __name__=='__main__':run()
