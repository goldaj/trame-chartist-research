import json
from hashlib import sha256
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
from research.token_grammar.wickchoir import read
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
    return dict(blocks=len(den),n=len(y),scores=dict(zip(['CUT','level','change','joint','calendar','lag'],out)),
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
    t,a=read('H1',Path('input'),H)
    cap=int(np.searchsorted(t,END));t,a=t[:cap],a[:cap]
    assert sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    ref=Path('exotic54/private_predictions.npz')
    assert sha256(ref.read_bytes()).hexdigest()==REFPIN
    rr=np.load(ref,allow_pickle=False)
    et,y,pri,q=(rr[k] for k in ('t','y','prior','cut'))
    assert len(y)==43800 and et.max()<END
    o=et-H
    ix=np.searchsorted(t,et)
    np.testing.assert_array_equal(t[ix-1]+H,et)
    np.testing.assert_array_equal(t[ix],et)
    np.testing.assert_array_equal(y,a[ix,3]>a[ix-1,3])
    shortfx=fix>=day('2020-10-02')
    targets=t[1:]; origin=t[:-1]; yt=a[1:,3]>a[:-1,3]
    F,keep,kt=feats(origin,fix,p)
    SF,sk,ks=feats(origin,fix[shortfx],p[shortfx])
    long=keep&(targets<day('2020-01-01')-D)&(np.diff(t)==H)
    short=sk&(targets<SPLIT-D)&(origin>=day('2020-10-01'))&(np.diff(t)==H)
    M,ok,k=feats(o,fix,p)
    SM,sok,j=feats(o,fix[shortfx],p[shortfx])
    cut=day('2020-06-01')
    af=fix+30*H<=cut
    K,kk,_=feats(o[o<=cut],fix[af],p[af])
    np.testing.assert_array_equal(kk,ok[o<=cut])
    for u,w in zip(K,M):np.testing.assert_array_equal(u[kk],w[o<=cut][kk])
    def train(pool,features):
        fits=[]
        for f in features:
            sc=StandardScaler().fit(f[pool])
            lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(f[pool]),yt[pool])
            fits.append((sc,lr))
        return fits
    L=train(long,F);S=train(short,SF)
    out={'training':[int(long.sum()),int(np.unique(kt[long]).size),int(short.sum()),int(np.unique(ks[short]).size)]}
    for year in (2020,2021):
        beg=day(f'{year}-01-01'); end=day(f'{year+1}-01-01')
        va=(o>=beg)&(o<end)
        matched=ok[va]&(sok[va] if year==2021 else True)
        def apply(pairs,features):
            Q=[q[va]]
            for (sc,lr),f in zip(pairs,features):
                g=q[va].copy()
                g[matched]=expit(logit(g[matched])+np.clip(lr.decision_function(sc.transform(f[va][matched]))-lr.intercept_[0],-1,1)*.25)
                Q.append(g)
            return Q
        a1=apply(L,M)
        out[str(year)]={'matched':int(matched.sum()),'fixings':int(np.unique(k[va][matched]).size),
                       'long':score(et[va],y[va],pri[va],a1)}
        if year==2021:
            b1=apply(S,SM)
            out[str(year)]['short']=score(et[va],y[va],pri[va],b1)
            out[str(year)]['paired_long_minus_short_joint_ci']=score(et[va],y[va],pri[va],[q[va],q[va],q[va],a1[3],b1[3],q[va]])['bands'][1]
    print(json.dumps(out,sort_keys=True))
if __name__=='__main__':run()
