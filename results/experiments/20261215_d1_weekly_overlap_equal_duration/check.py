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
def run(ns,c,a,start):
    t,h,y,q,p,test,ok,train,F,amp,ao=ns['load_all']('D1',c,a)
    origin=t-h
    monday=origin-(origin-345600)%(7*h)
    age=(origin-monday)//h
    end=np.c_[monday,monday-np.where(age==0,h,0),monday-h]
    startslow=end-7*h
    assert np.all(end[:,1:]<=origin[:,None]-h)
    assert np.all(end<=origin[:,None])
    j,seen=ns['exact'](c,np.c_[origin,origin-h,end,startslow])
    v=seen.all(1)&ok&ao
    train=train&(t>=stamp(start-1))&(t<stamp(start)-h)&v
    eligible=test&ao
    test=test&v
    price=a[j,3]
    fast=np.sign(price[:,0]-price[:,1])
    slow=np.sign(price[:,2:5]-price[:,5:8])
    yy=y[test]; res={}; hit={}
    pb=t[test].astype('datetime64[s]').astype('datetime64[M]')
    B=np.asarray([pb==m for m in np.unique(pb)],dtype=int)
    J=np.random.default_rng(20261215).integers(len(B),size=(2000,len(B)))
    def score(names, probs, votes):
        hits=(votes==yy)
        hit[names]=hits
        res[names]=dict(BA=float(50*(hits[yy].mean()+hits[~yy].mean())),Brier=float(np.mean((probs-yy)**2)))
    score('TWIN',q[test],q[test]>p[test])
    modes=('overlap','monday_shift','always_shift')
    contrasts={}
    for i,mode in enumerate(modes):
        features=np.c_[fast,slow[:,i],np.eye(7)[age]]
        name=mode+'_with_product'
        for k,z in [(mode+'_marginals',features),(name,np.c_[features,fast*slow[:,i]])]:
            pr=fit(z,y,train,test)
            score(k,pr,pr>.5)
        monday_mask=test&(age==0)
        res[name]['monday_agreement']=float((fast[monday_mask]==slow[monday_mask,i]).mean())
        res[name]['monday_n']=int(monday_mask.sum())
        for k in ('TWIN',mode+'_marginals')+(() if i==0 else ('overlap_with_product',)):
            d=hit[name].astype(int)-hit[k]
            dd=50*((B@(d*yy))[J].sum(1)/(B@yy)[J].sum(1)+(B@(d*~yy))[J].sum(1)/(B@~yy)[J].sum(1))
            contrasts[name+'_vs_'+k]=dict(BA_points=res[name]['BA']-res[k]['BA'],CI=np.quantile(dd,[.025,.975]).tolist())
    res['contrasts']=contrasts
    return dict(n_possible=int(sum(eligible)),n=int(sum(test)),train=int(sum(train)),age_counts=np.bincount(age[test],minlength=7).tolist(),result=res)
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
