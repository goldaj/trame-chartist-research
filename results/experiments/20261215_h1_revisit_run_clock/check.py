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
    for name,z in [('counts',C),('rotated',np.c_[C,Y]),('revisit',np.c_[C,X])]:
        z=np.where(np.isfinite(z),z,0)
        pr=fit(z,y,train,test)
        score(name,np.where(keep[test],pr,q[test]),np.where(keep[test],pr>.5,base))
    for k in ('CUT','counts','rotated'):
        d=hit['revisit'].astype(int)-hit[k]
        dd=50*((B@(d*yy))[J].sum(1)/(B@yy)[J].sum(1)+(B@(d*~yy))[J].sum(1)/(B@~yy)[J].sum(1))
        res['revisit_vs_'+k]=dict(BA_points=res['revisit']['BA']-res[k]['BA'],CI=np.quantile(dd,[.025,.975]).tolist())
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
