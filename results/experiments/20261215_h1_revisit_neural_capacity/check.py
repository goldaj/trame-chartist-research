from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
def stamp(y):
    return int(np.datetime64(str(y),'s').astype('int64'))
def sig(x):return 1/(1+np.exp(-np.clip(x,-30,30)))
def fit(z,y,train,test):
    A=z[train]; u=A.mean(0);v=np.maximum(A.std(0),1e-8)
    X=np.c_[np.ones(len(z)),np.clip((z-u)/v,-4,4)]
    X0=X[train];Y=y[train]
    weights=np.where(Y,.5/Y.mean(),.5/(~Y).mean())
    w=np.zeros(X0.shape[1])
    for _ in range(100):
        grad=X0.T@((sig(X0@w)-Y)*weights)/len(Y)
        w-=.25*(grad+.01*np.r_[0,w[1:]])
    return sig(X[test]@w)
def word_traits(w):
    seq=np.arange(w.shape[1])
    last=w[:,-1]
    run=w.shape[1]-(np.where(w!=last[:,None],seq,-1).max(1)+1)
    ret=(w[:,1:]==0)&(w[:,:-1]!=0)
    ix=np.where(ret,np.arange(1,w.shape[1]),-1).max(1)
    age=np.where(ix>=0,w.shape[1]-1-ix,13)
    return np.c_[run,ret.sum(1),age,last*run]
def read_shape(c,a,t,h):
    w=t[:,None]-h-3600*np.arange(24,0,-1)
    j=np.searchsorted(c,w)
    j=np.minimum(j,len(c)-1)
    valid=(c[j]==w).all(1)&np.isfinite(a[j,3]).all(1)&(a[j,3]>0).all(1)
    assert np.all(c[j[valid]]<t[valid,None]-h)
    p=a[j,3]; p[~valid]=1
    lo=p[:,:12].min(1)[:,None];hi=p[:,:12].max(1)[:,None]
    word=(p[:,12:]>hi).astype(int)-(p[:,12:]<lo).astype(int)
    return word,valid
def tiny(A, y, T, width, seed):
    m=A.mean(0);v=np.maximum(A.std(0),1e-8)
    A=np.clip((A-m)/v,-4,4);T=np.clip((T-m)/v,-4,4)
    rng=np.random.default_rng(seed)
    W=rng.normal(0,.1,(A.shape[1],24))[:,:width].copy()
    O=rng.normal(0,.1,24)[:width].copy()
    P=[W,np.zeros(width),O,np.zeros(1)]
    M=[np.zeros_like(p) for p in P];V=[np.zeros_like(p) for p in P]
    wc=np.where(y,.5/y.mean(),.5/(~y).mean())
    result={}
    for i in range(1,181):
        h=np.tanh(A@P[0]+P[1]);o=sig(h@P[2]+P[3]);d=(o-y)*wc/len(y)
        dh=d[:,None]*P[2][None,:]*(1-h*h)
        G=[A.T@dh+.01*P[0],dh.sum(0),h.T@d+.01*P[2],np.array([d.sum()])]
        for j,g in enumerate(G):
            M[j]=.9*M[j]+.1*g;V[j]=.999*V[j]+.001*g*g
            P[j]-=.01*(M[j]/(1-.9**i))/(np.sqrt(V[j]/(1-.999**i))+1e-8)
        if i in (30,180):
            result[i]=sig(np.tanh(T@P[0]+P[1])@P[2]+P[3])
    return result
def run(ns,c,a,start):
    t,h,y,q,p,test,ok,train,F,amp,valid=ns['load_all']('H1',c,a)
    word,keep=read_shape(c,a,t,h)
    n=len(c)//2; fake=a.copy(); fake[n:,3]*=7
    prior=t-h<=c[n]
    m,visible=read_shape(c,fake,t[prior],h)
    np.testing.assert_array_equal(m,word[prior]);np.testing.assert_array_equal(visible,keep[prior])
    w=np.array([[-1,-1,0,1],[0,-1,1,-1]])
    assert (np.sort(w[0])==np.sort(w[1])).all() and (word_traits(w)[0]!=word_traits(w)[1]).any()
    C=np.c_[q-p,np.stack([(word==k).sum(1) for k in (-1,0,1)],axis=1)]
    X=word_traits(word);Y=word_traits(np.roll(word,6,axis=1))
    train&=(t>=stamp(start-1))&(t<stamp(start)-h)&valid&keep
    test&=valid
    yy=y[test]; res={}; hit={}
    pb=t[test].astype('datetime64[s]').astype('datetime64[M]')
    B=np.asarray([pb==m for m in np.unique(pb)],dtype=int)
    J=np.random.default_rng(20261215).integers(len(B),size=(2000,len(B)))
    base=q[test]>p[test]
    def score(names, probs, votes):
        hits=(votes==yy)
        hit[names]=hits
        res[names]=dict(BA=float(50*(hits[yy].mean()+hits[~yy].mean())),Brier=float(np.mean((probs-yy)**2)),changed=int(np.sum(votes!=base)))
    score('CUT',q[test],base)
    from time import process_time
    z=np.c_[C,X]
    fitp=fit(z,y,train,test)
    score('linear',np.where(keep[test],fitp,q[test]),np.where(keep[test],fitp>.5,base))
    expected=56.628076340917886 if start==2018 else 54.88897602049555
    np.testing.assert_allclose(res['linear']['BA'],expected,rtol=0,atol=1e-10)
    times={}
    for width in (4,24):
        preds=[]
        for seed in (20261215,20261216):
            u=process_time();est=tiny(z[train],y[train],z[test],width,seed)
            times[f'{width}_{seed}_through_180']=process_time()-u
            preds.append(est)
            for epochs,pr in est.items():
                score(f'n{width}_{epochs}_{seed}',np.where(keep[test],pr,q[test]),np.where(keep[test],pr>.5,base))
        for epochs in (30,180):
            pr=(preds[0][epochs]+preds[1][epochs])/2
            name=f'n{width}_{epochs}_mean'
            score(name,np.where(keep[test],pr,q[test]),np.where(keep[test],pr>.5,base))
            for k in ('CUT','linear'):
                d=hit[name].astype(int)-hit[k]
                dd=50*((B@(d*yy))[J].sum(1)/(B@yy)[J].sum(1)+(B@(d*~yy))[J].sum(1)/(B@~yy)[J].sum(1))
                res[name+'_vs_'+k]=dict(BA_points=res[name]['BA']-res[k]['BA'],CI=np.quantile(dd,[.025,.975]).tolist())
    res['cpu_seconds']=times
    return dict(n=int(sum(test)),covered=int(sum(test&keep)),train=int(sum(train)),result=res)
def main():
    f=Path(sys.argv[1]).read_bytes()
    assert sha1(f'blob {len(f)}\0'.encode()+f).hexdigest()=='10c6180e85ec6d893f128f902da9568d4825835b'
    ns={'__name__':'__library__'};exec(f,ns)
    c,a=ns['read']('H1',Path('input'),3600);assert np.all(c<=stamp(2022))
    k=c<stamp(2022);c,a=c[k],a[k]
    assert sha256(c.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()==ns['PIN']
    out={}
    for s in (2018,2020):
        b={'__name__':'__library__'};exec(f,b)
        b.update(START=stamp(s),END=stamp(s+2))
        k=c<b['END']
        out[str(s)]=run(b,c[k],a[k],s)
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
